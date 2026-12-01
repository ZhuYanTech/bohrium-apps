import csv
from decimal import Decimal
import logging
from pathlib import Path
import re
from shutil import copyfile
from tempfile import TemporaryDirectory
from urllib.error import URLError
from urllib.request import urlopen

from Bio.PDB import MMCIFParser, PDBIO
from propka.lib import parse_res_string
from propka.output import write_pka
from propka.run import single


MAX_BYTES = 50 * 1024 * 1024
COLUMNS = (
    "Structure", "Residue", "Position", "Chain", "pKa", "Model pKa",
    "Shift", "Ligand atom type", "Coupling note",
)
LOGGER = logging.getLogger(__name__)


def load_structure(upload, pdb_id, directory):
    pdb_id = pdb_id.strip().upper()
    if bool(upload) == bool(pdb_id):
        raise ValueError("Provide exactly one structure file or PDB identifier.")
    if upload is None:
        if not re.fullmatch(r"[0-9][A-Z0-9]{3}", pdb_id):
            raise ValueError("PDB identifier must have four alphanumeric characters and start with a digit.")
        try:
            with urlopen(f"https://files.rcsb.org/download/{pdb_id}.pdb", timeout=25) as response:
                data = response.read(MAX_BYTES + 1)
        except URLError as exc:
            raise ValueError(f"Could not fetch {pdb_id} from RCSB. You can upload the structure.") from exc
        if len(data) > MAX_BYTES:
            raise ValueError("Structure exceeds the 50 MiB limit.")
        path = directory / "structure.pdb"
        path.write_bytes(data)
        return path, pdb_id, False

    extension = upload.suffix.lower()
    if extension not in {".pdb", ".ent", ".cif", ".mmcif"}:
        raise ValueError("Upload a PDB, ENT, CIF, or mmCIF structure.")
    if not 0 < upload.stat().st_size <= MAX_BYTES:
        raise ValueError("Structure must be nonempty and at most 50 MiB.")
    path = directory / "structure.pdb"
    converted = extension in {".cif", ".mmcif"}
    if converted:
        model = MMCIFParser(QUIET=True).get_structure("structure", upload)
        writer = PDBIO()
        writer.set_structure(model)
        try:
            writer.save(str(path))
        except (ValueError, TypeError) as exc:
            raise ValueError("Could not represent the mmCIF identifiers or coordinates in PDB format.") from exc
    else:
        copyfile(upload, path)
    name = re.sub(r"[^\w.-]", "_", upload.stem).strip("._-") or "structure"
    return path, name, converted


def tokens(value):
    values = re.split(r"[\s,]+", value.strip())
    return list(dict.fromkeys(item for item in values if item))


def selection_options(path, chains_value, residues_value):
    observed = set()
    with path.open(encoding="ascii", errors="replace") as stream:
        for line in stream:
            if len(line) >= 27 and line.startswith(("ATOM  ", "HETATM")):
                observed.add((line[21], int(line[22:26]), line[26]))
    if not observed:
        raise ValueError("The structure contains no PDB atom records.")

    args = []
    chains = tokens(chains_value)
    if chains:
        available = {chain for chain, _, _ in observed}
        selected = [" " if name.casefold() == "blank" else name for name in chains]
        missing = [name for name, chain in zip(chains, selected) if chain not in available]
        if missing:
            LOGGER.warning("Requested chains absent: %s", ", ".join(missing))
        selected = [chain for chain in selected if chain in available]
        if not selected:
            raise ValueError("No requested chain is present in the structure.")
        observed = {site for site in observed if site[0] in selected}
        for chain in selected:
            args.extend(("--chain", chain))

    residues = tokens(residues_value)
    if residues:
        selected = []
        for value in residues:
            chain, number, insert = parse_res_string(value)
            chain = " " if chain.casefold() == "blank" else chain
            if (chain, number, insert) in observed:
                selected.append(f"{chain.strip() or '_'}:{number}{insert.strip()}")
            else:
                LOGGER.warning("Requested residue absent from selected chains: %s", value)
        if not selected:
            raise ValueError("No requested residue is present in the selected structure.")
        args.extend(("--titrate_only", ",".join(selected)))
    return args


def summary_rows(molecule, name):
    parameters = molecule.version.parameters
    groups = molecule.conformations["AVR"].groups
    for group_type in parameters.write_out_order:
        for group in groups:
            if group.residue_type != group_type:
                continue
            summary = group.get_summary_string(parameters.remove_penalised_group)
            if not summary:
                continue
            atom = group.atom
            ligand = atom.type == "hetatm"
            pka = f"{group.pka_value:.2f}"
            model_pka = f"{group.model_pka:.2f}"
            note = summary.partition("NB:")[2].strip()
            yield (
                name, group.residue_type.strip(), atom.name if ligand else f"{atom.res_num}{atom.icode.strip()}",
                "" if atom.chain_id == "_" else atom.chain_id, pka, model_pka,
                f"{Decimal(pka) - Decimal(model_pka):.2f}", group.type if ligand else "N/A",
                f"NB: {note}" if note else "N/A",
            )


def run(options, upload, dest):
    window = (options.window_min, options.window_max, options.window_step)
    grid = (options.grid_min, options.grid_max, options.grid_step)
    for label, (start, end, step) in (("Folding window", window), ("Stability grid", grid)):
        if end <= start or step > end - start:
            raise ValueError(f"{label} must have min < max and a step no greater than the span.")
    dest.mkdir(parents=True, exist_ok=True)
    root_logger = logging.getLogger()
    handler = logging.FileHandler(dest / "run.log", encoding="utf-8", mode="w")
    handler.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
    root_logger.addHandler(handler)
    try:
        with TemporaryDirectory(prefix="propka-") as folder:
            path, name, converted = load_structure(upload, options.pdb_id, Path(folder))
            LOGGER.warning(
                "PROPKA 3.5.1 structure=%s mmCIF_conversion=%s target_pH=%s window=%s grid=%s coupled=%s keep_protons=%s",
                name, converted, options.ph, window, grid, options.show_coupled, options.keep_protons,
            )
            args = ["--quiet", "--pH", str(options.ph), "--window", *map(str, window), "--grid", *map(str, grid)]
            args.extend(selection_options(path, options.chains, options.titrate_only))
            if options.show_coupled:
                args.append("--display-coupled-residues")
            if options.keep_protons:
                args.append("--keep-protons")
            molecule = single(path, optargs=args, write_pka=False)
            rows = list(summary_rows(molecule, name))
            if not rows:
                raise ValueError("PROPKA did not report any titratable groups for this input and selection.")
            suffix = "_alt_state.pka" if options.show_coupled else ".pka"
            write_pka(molecule, molecule.version.parameters, filename=str(dest / (name + suffix)), conformation="AVR")
            with (dest / "propka-results.csv").open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(COLUMNS)
                writer.writerows(rows)
            LOGGER.warning("Structures processed: 1. Summary rows: %d.", len(rows))
    finally:
        root_logger.removeHandler(handler)
        handler.close()
