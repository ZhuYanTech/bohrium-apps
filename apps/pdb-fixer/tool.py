import gzip
import json
import re
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

from openmm.app import PDBFile, PDBxFile
from pdbfixer import PDBFixer


MAX_STRUCTURE_BYTES = 50 * 1024 * 1024


def read_structure(upload: Path | None, pdb_id: str) -> tuple[bytes, str]:
    identifier = pdb_id.strip().upper()
    if (upload is None) == (not identifier):
        raise ValueError("请在结构文件和 RCSB PDB 编号中选择一项。")
    if upload is not None:
        source = upload.name
        reader = gzip.open if upload.suffix.lower() == ".gz" else open
        with reader(upload, "rb") as stream:
            coordinates = stream.read(MAX_STRUCTURE_BYTES + 1)
    else:
        if re.fullmatch(r"[0-9][A-Z0-9]{3}", identifier) is None:
            raise ValueError("请输入四位 PDB 编号，例如 1UBQ。")
        source = identifier
        with urlopen(f"https://files.rcsb.org/download/{identifier}.cif", timeout=30) as stream:
            coordinates = stream.read(MAX_STRUCTURE_BYTES + 1)
    if not coordinates or len(coordinates) > MAX_STRUCTURE_BYTES:
        raise ValueError("结构文件须包含坐标，解压后的大小上限为 50 MiB。")
    return coordinates, source


def repair(options, upload: Path | None, output: Path) -> None:
    if options.add_residues and not options.add_heavy_atoms:
        raise ValueError("补全缺失残基需要同时开启补全缺失重原子。")
    coordinates, source = read_structure(upload, options.pdb_id)
    models = sum(line.startswith(b"MODEL ") for line in coordinates.splitlines())
    if models > 1:
        raise ValueError("请上传单模型结构。")
    with TemporaryDirectory() as workspace:
        input_path = Path(workspace) / "input.structure"
        input_path.write_bytes(coordinates)
        fixer = PDBFixer(filename=str(input_path))
        chains = list(fixer.topology.chains())
        remove = {entry.strip() for entry in options.remove_chains.split(",") if entry.strip()}
        chain_ids = {chain.id for chain in chains}
        unknown = remove - chain_ids
        if unknown:
            raise ValueError(f"结构中没有这些链：{', '.join(sorted(unknown))}")
        if chains and remove == chain_ids:
            raise ValueError("至少保留一条链。")
        if remove:
            fixer.removeChains([chain.index for chain in chains if chain.id in remove])
        fixer.findMissingResidues()
        if not options.add_residues:
            fixer.missingResidues.clear()
        if options.replace_nonstandard:
            fixer.findNonstandardResidues()
            fixer.replaceNonstandardResidues()
        if options.heterogens != "all":
            fixer.removeHeterogens(keepWater=options.heterogens == "water")
        residue_count = sum(map(len, fixer.missingResidues.values()))
        added_heavy = 0
        if options.add_heavy_atoms:
            before = fixer.topology.getNumAtoms()
            fixer.findMissingAtoms()
            fixer.addMissingAtoms()
            added_heavy = fixer.topology.getNumAtoms() - before
        added_hydrogen = 0
        if options.add_hydrogens:
            before = fixer.topology.getNumAtoms()
            fixer.addMissingHydrogens(options.ph)
            added_hydrogen = fixer.topology.getNumAtoms() - before

        writer, filename = (
            (PDBFile, "fixed.pdb") if options.output_format == "pdb" else (PDBxFile, "fixed.cif")
        )
        if not fixer.topology.getNumAtoms():
            raise ValueError("所选处理条件移除了所有原子。")
        output.mkdir(parents=True, exist_ok=True)
        with (output / filename).open("w", encoding="utf-8") as stream:
            writer.writeFile(fixer.topology, fixer.positions, stream, keepIds=True)
        report = {
            "source": source,
            "structure": filename,
            "chains": [chain.id for chain in fixer.topology.chains()],
            "removed_chains": sorted(remove),
            "heterogens": options.heterogens,
            "replace_nonstandard": options.replace_nonstandard,
            "included_missing_residues": residue_count,
            "heavy_atom_count_change": added_heavy,
            "hydrogen_step_atom_count_change": added_hydrogen,
            "ph": options.ph if options.add_hydrogens else None,
        }
        (output / "processing.json").write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
