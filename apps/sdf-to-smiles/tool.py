import csv
from rdkit import Chem

def checked_file(field):
    from pathlib import Path
    path = Path(field.get_full_path())
    if not 0 < path.stat().st_size <= 50*1024*1024:
        raise ValueError("File must be nonempty and at most 50 MiB.")
    return path

def run(options, output):
    path=checked_file(options.ligands)
    output.mkdir(parents=True,exist_ok=True)
    valid=0
    with path.open("rb") as source, (output/"molecules.smi").open("w",encoding="utf-8") as smiles, \
         (output/"results.csv").open("w",encoding="utf-8",newline="") as csv_out:
        results=csv.writer(csv_out)
        results.writerow(("record","name","smiles","status"))
        for index,mol in enumerate(Chem.ForwardSDMolSupplier(source,removeHs=True),1):
            if mol is None or mol.GetNumAtoms()==0:
                results.writerow((index,"","","invalid"))
                continue
            name=" ".join(mol.GetProp("_Name").split()) if mol.HasProp("_Name") else f"molecule_{index}"
            value=Chem.MolToSmiles(mol,canonical=True,isomericSmiles=options.stereochemistry)
            smiles.write(f"{value}\t{name}\n")
            results.writerow((index,name,value,"converted"))
            valid+=1
    if not valid:
        raise ValueError("The input did not contain a readable molecule.")
