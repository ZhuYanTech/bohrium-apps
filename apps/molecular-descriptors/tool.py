import csv
import io
import math
from numbers import Integral, Real

from rdkit import Chem, rdBase
from rdkit.Chem import Crippen, Descriptors, MACCSkeys, QED, rdFingerprintGenerator, rdMolDescriptors
from rdkit.Contrib.SA_Score import sascorer

MAX_INPUT_BYTES = 1024 * 1024
MAX_SMILES_LENGTH = 16384
MAX_RECORDS = 5000
MAX_HEAVY_ATOMS = 500
IDENTIFIERS = ("Name", "SMILES")
PROPERTIES = (
    "Formula", "MW", "ExactMolWt", "LogP", "TPSA", "HBA", "HBD", "Rotatable Bonds",
    "Aromatic Rings", "Rings", "Fsp3", "MR", "Formal Charge", "Atom Count", "Bond Count",
)
RULES = ("QED", "SA Score", "Lipinski Violations", "Veber Violations", "Ghose Violations")
FINGERPRINTS = ("Morgan ECFP4", "Morgan On Bits", "MACCS Keys", "MACCS On Bits")
CATALOG = tuple(name for name, _ in Descriptors.descList if name not in PROPERTIES + RULES)
MORGAN = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)


def read_text(pasted, source):
    if bool(pasted.strip()) == bool(source):
        raise ValueError("Provide either pasted SMILES or one uploaded SMILES file")
    if source:
        with source.open("rb") as handle:
            data = handle.read(MAX_INPUT_BYTES + 1)
    else:
        data = pasted.encode("utf-8")
    if len(data) > MAX_INPUT_BYTES:
        raise ValueError("SMILES input exceeds 1 MiB")
    return data.decode("utf-8-sig")


def read_rows(text, extension):
    first = next((line for line in text.splitlines() if line.strip()), "")
    if not first:
        return []
    if extension == ".csv":
        delimiter = ","
    elif extension == ".tsv" or "\t" in first:
        delimiter = "\t"
    elif "," in first:
        delimiter = ","
    else:
        return [read_plain_row(line) for line in text.splitlines() if line.strip()]

    csv.field_size_limit(MAX_INPUT_BYTES)
    rows = [row for row in csv.reader(io.StringIO(text), delimiter=delimiter) if any(value.strip() for value in row)]
    if not rows:
        return []
    headers = [item.casefold().strip() for item in rows[0]]
    if "smiles" not in headers:
        return [read_tabular_row(row) for row in rows]
    smiles_column = headers.index("smiles")
    name_column = next((headers.index(key) for key in ("name", "id", "title", "compound") if key in headers), None)
    return [
        (
            row[name_column].strip() if name_column is not None and len(row) > name_column else "",
            row[smiles_column].strip() if len(row) > smiles_column else "",
        )
        for row in rows[1:]
    ]


def read_plain_row(line):
    name, separator, smiles = line.partition("\t")
    if separator:
        return name.strip(), smiles.strip()
    return "", name.strip()


def read_tabular_row(row):
    if len(row) == 1:
        return "", row[0].strip()
    if len(row) == 2:
        return row[0].strip(), row[1].strip()
    return row[0].strip(), ""


def parse_molecule(smiles):
    if not smiles or len(smiles) > MAX_SMILES_LENGTH or any(char.isspace() for char in smiles):
        raise ValueError("Expected one valid SMILES string in this entry")
    params = Chem.SmilesParserParams()
    params.parseName = False
    with rdBase.BlockLogs():
        molecule = Chem.MolFromSmiles(smiles, params)
    if molecule is None or not molecule.GetNumAtoms():
        raise ValueError("Invalid SMILES")
    if molecule.GetNumHeavyAtoms() > MAX_HEAVY_ATOMS:
        raise ValueError(f"More than {MAX_HEAVY_ATOMS} heavy atoms")
    if any(atom.HasQuery() or atom.GetAtomicNum() == 0 for atom in molecule.GetAtoms()):
        raise ValueError("Wildcard and query atoms have undefined descriptors")
    return molecule


def property_values(molecule):
    return {
        "Formula": rdMolDescriptors.CalcMolFormula(molecule),
        "MW": Descriptors.MolWt(molecule),
        "ExactMolWt": Descriptors.ExactMolWt(molecule),
        "LogP": Crippen.MolLogP(molecule),
        "TPSA": rdMolDescriptors.CalcTPSA(molecule),
        "HBA": rdMolDescriptors.CalcNumHBA(molecule),
        "HBD": rdMolDescriptors.CalcNumHBD(molecule),
        "Rotatable Bonds": rdMolDescriptors.CalcNumRotatableBonds(molecule),
        "Aromatic Rings": rdMolDescriptors.CalcNumAromaticRings(molecule),
        "Rings": rdMolDescriptors.CalcNumRings(molecule),
        "Fsp3": rdMolDescriptors.CalcFractionCSP3(molecule),
        "MR": Crippen.MolMR(molecule),
        "Formal Charge": Chem.GetFormalCharge(molecule),
        "Atom Count": Chem.AddHs(molecule).GetNumAtoms(),
        "Bond Count": molecule.GetNumBonds(),
    }


def rule_values(molecule, properties):
    weight = properties["MW"]
    logp = properties["LogP"]
    return {
        "QED": QED.qed(molecule),
        "SA Score": sascorer.calculateScore(molecule),
        "Lipinski Violations": sum((weight > 500, logp > 5, properties["HBD"] > 5, properties["HBA"] > 10)),
        "Veber Violations": sum((properties["Rotatable Bonds"] > 10, properties["TPSA"] > 140)),
        "Ghose Violations": sum((
            not 160 <= weight <= 480,
            not -0.4 <= logp <= 5.6,
            not 20 <= properties["Atom Count"] <= 70,
            not 40 <= properties["MR"] <= 130,
        )),
    }


def fingerprint_values(molecule):
    morgan = MORGAN.GetFingerprint(molecule)
    maccs = MACCSkeys.GenMACCSKeys(molecule).ToBitString()[1:]
    return {
        "Morgan ECFP4": morgan.ToBitString(),
        "Morgan On Bits": morgan.GetNumOnBits(),
        "MACCS Keys": maccs,
        "MACCS On Bits": maccs.count("1"),
    }


def format_cell(value):
    if isinstance(value, Integral):
        return int(value)
    if isinstance(value, Real):
        return round(float(value), 4) if math.isfinite(value) else ""
    return value


def calculate(pasted, source, preset, output):
    text = read_text(pasted, source)
    entries = read_rows(text, source.suffix.lower() if source else "")
    if not 1 <= len(entries) <= MAX_RECORDS:
        raise ValueError(f"Provide 1 to {MAX_RECORDS} SMILES entries")
    selected = {
        "all": PROPERTIES + RULES + CATALOG,
        "physicochemical": PROPERTIES,
        "drug-likeness": PROPERTIES + RULES,
        "fingerprints": FINGERPRINTS,
    }[preset]

    output.mkdir(parents=True, exist_ok=True)
    failed = 0
    table_path = output / "descriptors.csv"
    log_path = output / "run.log"
    with table_path.open("w", encoding="utf-8", newline="") as csv_file, log_path.open("w", encoding="utf-8") as log:
        columns = IDENTIFIERS + selected + ("error",)
        writer = csv.DictWriter(csv_file, fieldnames=columns)
        writer.writeheader()
        log.write(f"RDKit {rdBase.rdkitVersion}\nPreset: {preset}\nEntries: {len(entries)}\n")
        for index, (name, smiles) in enumerate(entries, 1):
            row = {"Name": name or f"compound-{index}", "SMILES": smiles}
            try:
                molecule = parse_molecule(smiles)
                if preset == "fingerprints":
                    row.update(fingerprint_values(molecule))
                else:
                    row.update(property_values(molecule))
                    if preset in ("all", "drug-likeness"):
                        row.update(rule_values(molecule, row))
                    if preset == "all":
                        catalog = Descriptors.CalcMolDescriptors(molecule, missingVal=None)
                        row.update({key: catalog.get(key) for key in CATALOG})
            except (ValueError, RuntimeError, OverflowError, ZeroDivisionError) as issue:
                row["error"] = str(issue)
                failed += 1
                log.write(f"Entry {index}: {issue}\n")
            writer.writerow({key: format_cell(value) for key, value in row.items()})
        log.write(f"\nSuccessful: {len(entries) - failed}\nFailed: {failed}\n")
