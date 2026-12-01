import csv
import math
import re
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from rdkit import Chem, rdBase

MAX_BYTES = 50 * 1024 * 1024
MAX_RECORDS = 10
SECTION_PATTERN = re.compile(r"(?im)^[ \t]*@<TRIPOS>([A-Z0-9_]+)[ \t]*\r?$")
FIELDS = ("input_name", "source_format", "status", "smiles", "output_file", "error")


def read_input(pasted, source):
    if bool(pasted.strip()) == bool(source):
        raise ValueError("Provide either pasted MOL2 text or one file")
    if source:
        with source.open("rb") as stream:
            raw = stream.read(MAX_BYTES + 1)
    else:
        raw = pasted.encode("utf-8")
    if len(raw) > MAX_BYTES:
        raise ValueError("MOL2 input exceeds 50 MiB")
    return raw.decode("utf-8-sig").replace("\r\n", "\n")


def split_molecules(text):
    starts = [match.start() for match in SECTION_PATTERN.finditer(text) if match.group(1).upper() == "MOLECULE"]
    if not starts:
        raise ValueError("No @<TRIPOS>MOLECULE section found")
    if len(starts) > MAX_RECORDS:
        raise ValueError(f"Use no more than {MAX_RECORDS} MOL2 records")
    if any(line.strip() and not line.lstrip().startswith("#") for line in text[:starts[0]].splitlines()):
        raise ValueError("Unexpected input before the first MOL2 record")
    ends = starts[1:] + [len(text)]
    return [text[start:end].strip() + "\n" for start, end in zip(starts, ends)]


def ident_name(value, fallback):
    chars = (character if character.isprintable() else " " for character in value)
    return " ".join("".join(chars).split())[:120] or fallback


def read_sections(block):
    sections = {}
    markers = list(SECTION_PATTERN.finditer(block))
    for index, marker in enumerate(markers):
        end = markers[index + 1].start() if index + 1 < len(markers) else len(block)
        name = marker.group(1).upper()
        if name in sections:
            raise ValueError(f"Duplicate {name} section")
        contents = block[marker.end():end].strip("\n")
        sections[name] = [line.strip() for line in contents.splitlines() if not line.lstrip().startswith("#")]
    return sections


def validate_mol2(sections):
    header = sections["MOLECULE"]
    if len(header) < 2:
        raise ValueError("Missing MOL2 molecule header or atom and bond counts")
    counts = header[1].split()
    if len(counts) < 2:
        raise ValueError("Expected atom and bond counts on the second MOL2 header line")
    atom_count, bond_count = map(int, counts[:2])
    if atom_count < 1 or bond_count < 0:
        raise ValueError("Invalid atom or bond count")
    atoms = [line.split() for line in sections.get("ATOM", ()) if line]
    bonds = [line.split() for line in sections.get("BOND", ()) if line]
    if len(atoms) != atom_count or len(bonds) != bond_count:
        raise ValueError("Atom or bond counts do not match their MOL2 records")
    if atom_count > 1 and not bonds:
        raise ValueError("Multi-atom MOL2 records need bond connectivity")
    if any(len(row) < 6 for row in atoms) or any(len(row) < 4 for row in bonds):
        raise ValueError("An atom or bond record is truncated")
    atom_ids = {int(row[0]) for row in atoms}
    bond_ids = {int(row[0]) for row in bonds}
    if len(atom_ids) != atom_count or len(bond_ids) != bond_count:
        raise ValueError("Duplicate atom or bond identifier")
    for row in bonds:
        first, second = map(int, row[1:3])
        if first not in atom_ids or second not in atom_ids or first == second:
            raise ValueError("A bond references invalid atom identifiers")
    coordinates = {tuple(map(float, row[2:5])) for row in atoms}
    if any(not math.isfinite(value) for point in coordinates for value in point):
        raise ValueError("Atom coordinates must be finite")
    if atom_count > 1 and len(coordinates) == 1:
        raise ValueError("All atoms occupy the same point")


def canonical_smiles(block, directory):
    with rdBase.BlockLogs():
        try:
            molecule = Chem.MolFromMol2Block(block, sanitize=True, removeHs=False)
        except (RuntimeError, ValueError):
            molecule = None
        fallback_used = molecule is None
        if fallback_used:
            source = directory / "input.mol2"
            translated = directory / "translated.sdf"
            source.write_text(block, encoding="utf-8")
            translated.unlink(missing_ok=True)
            try:
                native = subprocess.run(
                    ["obabel", "-imol2", str(source), "-osdf", "-O", str(translated)],
                    capture_output=True, check=False, timeout=60,
                )
            except subprocess.TimeoutExpired as exc:
                raise ValueError("Open Babel conversion timed out") from exc
            if native.returncode or not translated.is_file() or not translated.stat().st_size:
                raise ValueError("Open Babel could not translate the MOL2 record to SDF")
            supplier = Chem.SDMolSupplier(str(translated), sanitize=True, removeHs=False)
            molecule = next(iter(supplier), None)
        if molecule is None or not molecule.GetNumAtoms():
            raise ValueError("MOL2 atom typing or bond chemistry could not be sanitized")
        smiles = Chem.MolToSmiles(Chem.RemoveHs(molecule), canonical=True, isomericSmiles=True)
        if not smiles:
            raise ValueError("Canonical SMILES export returned an empty value")
    return smiles, fallback_used


def export_name(name, fallback, used):
    base = re.sub(r"[^A-Za-z0-9_.-]+", "_", name).strip(".-_")[:80] or fallback
    stem = base
    suffix = 1
    while stem.casefold() in used:
        suffix += 1
        stem = f"{base}-{suffix}"
    used.add(stem.casefold())
    return f"{stem}.smi"


def write_table(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(fields)
        writer.writerows(rows)


def convert(pasted, source, job_name, output):
    molecules = split_molecules(read_input(pasted, source))
    output.mkdir(parents=True, exist_ok=True)
    results = []
    successes = []
    used = set()
    with TemporaryDirectory(prefix="mol2-smiles-") as work, (output / "run.log").open("w", encoding="utf-8") as log:
        directory = Path(work)
        log.write(f"{ident_name(job_name, 'MOL2 to SMILES batch')}\nInput format: MOL2\nRDKit {rdBase.rdkitVersion}\n")
        log.write(f"Records: {len(molecules)}\n")
        for index, block in enumerate(molecules, 1):
            label = f"molecule-{index}"
            name = label
            try:
                sections = read_sections(block)
                header = sections["MOLECULE"]
                name = ident_name(header[0] if header else "", label)
                validate_mol2(sections)
                smiles, fallback_used = canonical_smiles(block, directory)
                file_name = export_name(name, label, used)
                (output / file_name).write_text(smiles + "\n", encoding="utf-8")
            except (ValueError, RuntimeError, OSError) as exc:
                results.append((name, "mol2", "failed", "", "", str(exc)))
                log.write(f"Record {index} ({name}): failed. {exc}\n")
                continue
            results.append((name, "mol2", "success", smiles, file_name, ""))
            successes.append((name, smiles))
            route = "Open Babel SDF fallback" if fallback_used else "RDKit MOL2 reader"
            log.write(f"Record {index} ({name}): {file_name} via {route}\n")
        log.write(f"\nSuccessful: {len(successes)}\nFailed: {len(molecules) - len(successes)}\n")
    write_table(output / "results.tsv", FIELDS, results)
    if len(successes) > 1:
        write_table(output / "batch.smi.tsv", ("name", "smiles"), successes)
