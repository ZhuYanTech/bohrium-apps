import csv
import json
from pathlib import Path

from meeko import MoleculePreparation, PDBQTWriterLegacy
from rdkit import Chem
from rdkit.Chem import AllChem

MAX_BYTES=50*1024*1024
FLAGS={"flexible_amides","rigid_macrocycles","hydrate"}


def prepare_engine(text):
    settings=json.loads(text)
    if not isinstance(settings,dict) or set(settings)-FLAGS or any(type(value) is not bool for value in settings.values()):
        raise ValueError("JSON must use boolean values for flexible_amides, rigid_macrocycles or hydrate.")
    return MoleculePreparation(**settings)


def render(output, engine, records):
    rows=[]
    output.mkdir(parents=True,exist_ok=True)
    for i,molecule in enumerate(records,1):
        if i>10:
            raise ValueError("A maximum of ten molecules is supported.")
        title=" ".join(molecule.GetProp("_Name").split()) if molecule is not None and molecule.HasProp("_Name") else f"molecule_{i}"
        files=[]
        try:
            if molecule is None or not 1<=molecule.GetNumHeavyAtoms()<=300:
                raise ValueError("Expected a readable small molecule of up to 300 heavy atoms.")
            molecule=ensure_coordinates(molecule)
            for j,setup in enumerate(engine.prepare(molecule),1):
                data,ok,reason=PDBQTWriterLegacy.write_string(setup)
                if not ok:
                    raise ValueError(reason)
                filename=f"molecule_{i:03d}_{j:02d}.pdbqt"
                (output/filename).write_text(data,encoding="utf-8")
                files.append(filename)
            if not files:
                raise ValueError("Meeko returned no PDBQT conformer.")
            rows.append((i,title,"converted",";".join(files),""))
        except (ValueError,RuntimeError) as error:
            for filename in files:
                (output/filename).unlink(missing_ok=True)
            rows.append((i,title,"failed","",str(error)))
    with (output/"conversion.csv").open("w",encoding="utf-8",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("record","name","status","files","message"))
        writer.writerows(rows)
    if not any(row[2]=="converted" for row in rows):
        raise ValueError("No records were converted. See conversion.csv.")

def ensure_coordinates(molecule):
    filled=Chem.AddHs(molecule)
    params=AllChem.ETKDGv3()
    params.randomSeed=42
    if AllChem.EmbedMolecule(filled,params)<0:
        raise ValueError("RDKit could not generate coordinates.")
    return filled


def run(options, output):
    data=options.text
    if options.input_file is not None:
        if data.strip():
            raise ValueError("Choose one input mode.")
        path=Path(options.input_file.get_full_path())
        if path.stat().st_size>MAX_BYTES:
            raise ValueError("The file exceeds 50 MiB.")
        data=path.read_text(encoding="utf-8-sig")
    lines=[line.strip() for line in data.splitlines() if line.strip()]
    if not 1<=len(lines)<=10:
        raise ValueError("Supply one to ten SMILES lines.")
    records=[]
    for i,line in enumerate(lines,1):
        row=line.split(maxsplit=1)
        mol=Chem.MolFromSmiles(row[0]) if len(row[0])<=4000 else None
        if mol is not None:
            mol.SetProp("_Name",row[1] if len(row)==2 else f"molecule_{i}")
        records.append(mol)
    render(output,prepare_engine(options.config),records)
