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
    if not molecule.GetNumConformers() or not molecule.GetConformer().Is3D():
        raise ValueError("The SDF record needs a 3D conformer.")
    return Chem.AddHs(molecule,addCoords=True)


def run(options, output):
    path=Path(options.input_file.get_full_path())
    if not 0<path.stat().st_size<=MAX_BYTES:
        raise ValueError("The SDF must be nonempty and at most 50 MiB.")
    engine=prepare_engine(options.config)
    with path.open("rb") as stream:
        render(output,engine,Chem.ForwardSDMolSupplier(stream,removeHs=False))
