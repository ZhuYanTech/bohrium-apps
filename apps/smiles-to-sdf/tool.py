import csv
import io
import re
import shutil
from dataclasses import dataclass

from rdkit import Chem, rdBase
from rdkit.Chem import AllChem

FORMAT = "sdf"
MAX_RECORDS = 5000
MAX_HEAVY_ATOMS = 300
MAX_INPUT_BYTES = 50 * 1024 * 1024
NAME_HEADERS = ("name", "id", "title", "compound")


@dataclass(frozen=True)
class Record:
    smiles: str
    name: str = ""
    reverse_if_invalid: bool = False


def read_text(pasted, source):
    if pasted.strip() and source:
        raise ValueError("Use either pasted text or one input file")
    if source:
        with source.open("rb") as stream:
            data = stream.read(MAX_INPUT_BYTES + 1)
    else:
        data = pasted.encode("utf-8")
    if len(data) > MAX_INPUT_BYTES:
        raise ValueError("Input exceeds the 50 MiB limit")
    return data.decode("utf-8-sig")


def parse_records(text, suffix):
    first_line = next((line for line in text.splitlines() if line.strip()), "")
    if not first_line:
        return []
    delimiter = None
    if suffix == ".tsv" or "\t" in first_line:
        delimiter = "\t"
    elif suffix == ".csv" or "," in first_line:
        delimiter = ","
    if delimiter is None:
        records = []
        for line in text.splitlines():
            if line.strip():
                name, sep, value = line.partition("\t")
                records.append(Record(value.strip(), name.strip(), True) if sep else Record(name.strip()))
        return records

    rows = [row for row in csv.reader(io.StringIO(text), delimiter=delimiter) if any(cell.strip() for cell in row)]
    if not rows:
        return []
    header = [cell.strip().casefold() for cell in rows[0]]
    if "smiles" in header:
        smiles_index = header.index("smiles")
        name_index = next((header.index(key) for key in NAME_HEADERS if key in header), None)
        records = []
        for row in rows[1:]:
            smiles = row[smiles_index].strip() if len(row) > smiles_index else ""
            name = row[name_index].strip() if name_index is not None and len(row) > name_index else ""
            records.append(Record(smiles, name))
        return records
    records = []
    for row in rows:
        if len(row) == 1:
            records.append(Record(row[0].strip()))
        elif len(row) == 2:
            records.append(Record(row[1].strip(), row[0].strip(), True))
        else:
            records.append(Record(""))
    return records


def parse_molecule(value):
    if not value or len(value) > 65536 or any(character.isspace() for character in value):
        return None
    settings = Chem.SmilesParserParams()
    settings.parseName = False
    with rdBase.BlockLogs():
        return Chem.MolFromSmiles(value, settings)


def get_molecule(record, label):
    name = record.name
    molecule = parse_molecule(record.smiles)
    if molecule is None and record.reverse_if_invalid:
        molecule = parse_molecule(record.name)
        name = record.smiles
    if molecule is None or molecule.GetNumAtoms() == 0:
        raise ValueError("Invalid SMILES. Check the string or the SMILES column.")
    if molecule.GetNumHeavyAtoms() > MAX_HEAVY_ATOMS:
        raise ValueError(f"More than {MAX_HEAVY_ATOMS} heavy atoms.")
    if any(atom.HasQuery() or atom.GetAtomicNum() == 0 for atom in molecule.GetAtoms()):
        raise ValueError("Wildcard and query atoms cannot be embedded.")
    title = "".join(character if character.isprintable() else " " for character in name)
    title = " ".join(title.split())[:120] or label
    if title == "$$$$":
        title = label
    molecule.SetProp("_Name", title)
    return molecule, title


def make_conformer(molecule, add_hydrogens, optimize_geometry):
    if add_hydrogens:
        molecule = Chem.AddHs(molecule)
    parameters = AllChem.ETKDGv3()
    parameters.randomSeed = 42
    if AllChem.EmbedMolecule(molecule, parameters) < 0:
        raise ValueError("Coordinate generation failed for the submitted molecular graph.")
    if not optimize_geometry:
        return molecule, ""
    if not AllChem.UFFHasAllMoleculeParams(molecule):
        return molecule, "UFF parameters unavailable. Wrote the embedded coordinates."
    try:
        candidate = Chem.Mol(molecule)
        status = AllChem.UFFOptimizeMolecule(candidate, maxIters=500)
    except (RuntimeError, ValueError):
        return molecule, "UFF refinement failed. Wrote the embedded coordinates."
    if status:
        return candidate, "UFF did not converge within 500 iterations. Wrote the last coordinates."
    return candidate, ""


def safe_stem(title, label, used):
    stem = re.sub(r"[^A-Za-z0-9_.-]+", "_", title).strip(".-_")[:80] or label
    candidate = stem
    duplicate = 1
    while candidate.casefold() in used:
        duplicate += 1
        candidate = f"{stem}-{duplicate}"
    used.add(candidate.casefold())
    return candidate


def write_structure(molecule, destination):
    temporary = destination.with_suffix(".tmp")
    try:
        if FORMAT == "pdb":
            Chem.MolToPDBFile(molecule, str(temporary))
        else:
            with Chem.SDWriter(str(temporary)) as writer:
                writer.write(molecule)
        if not temporary.stat().st_size:
            raise OSError(f"No structure written to {destination.name}")
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)


def convert(pasted, source, add_hydrogens, optimize_geometry, output):
    text = read_text(pasted, source)
    records = parse_records(text, source.suffix.lower() if source else "")
    if not records or len(records) > MAX_RECORDS:
        raise ValueError(f"Provide 1 to {MAX_RECORDS} SMILES entries")
    output.mkdir(parents=True, exist_ok=True)
    used = {"batch"} if FORMAT == "sdf" else set()
    structures = []
    with (output / "run.log").open("w", encoding="utf-8") as log:
        log.write(f"RDKit {rdBase.rdkitVersion}\nOutput format: {FORMAT.upper()}\n")
        log.write(f"Entries: {len(records)}\nAdd hydrogens: {add_hydrogens}\nOptimize geometry: {optimize_geometry}\n")
        for index, record in enumerate(records, 1):
            label = f"compound-{index}"
            try:
                molecule, title = get_molecule(record, label)
                molecule, warning = make_conformer(molecule, add_hydrogens, optimize_geometry)
                destination = output / f"{safe_stem(title, label, used)}.{FORMAT}"
                write_structure(molecule, destination)
            except (ValueError, RuntimeError, OSError) as issue:
                log.write(f"Entry {index}: failed. {issue}\n")
                continue
            structures.append(destination)
            log.write(f"Entry {index}: wrote {destination.name}\n")
            if warning:
                log.write(f"  {warning}\n")
        if FORMAT == "sdf" and len(structures) > 1:
            with (output / "batch.sdf").open("wb") as batch:
                for structure in structures:
                    with structure.open("rb") as reader:
                        shutil.copyfileobj(reader, batch)
        log.write(f"\nSuccessful: {len(structures)}\nFailed: {len(records) - len(structures)}\n")
    if not structures:
        raise RuntimeError("No structures were generated. See run.log.")
