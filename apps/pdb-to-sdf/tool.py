import json
from rdkit import Chem

def checked_file(field):
    from pathlib import Path
    path = Path(field.get_full_path())
    if not 0 < path.stat().st_size <= 50*1024*1024:
        raise ValueError("File must be nonempty and at most 50 MiB.")
    return path

def run(options, output):
    text = checked_file(options.structure).read_text(encoding="utf-8")
    records = text.splitlines()
    if sum(row.startswith("MODEL ") for row in records)>1:
        raise ValueError("Extract a single model before conversion.")
    atom_count = sum(row.startswith(("ATOM  ","HETATM")) for row in records)
    if not 1 <= atom_count <= 20_000:
        raise ValueError("Provide one model with between 1 and 20000 atoms.")
    molecule = Chem.MolFromPDBBlock(text,sanitize=True,removeHs=options.remove_hydrogens,proximityBonding=options.proximity)
    if molecule is None or not molecule.GetNumAtoms():
        raise ValueError("RDKit could not interpret the PDB coordinates and bonds.")
    output.mkdir(parents=True,exist_ok=True)
    with Chem.SDWriter(str(output/"converted.sdf")) as writer:
        writer.write(molecule)
    result={"atoms":molecule.GetNumAtoms(),"bonds":molecule.GetNumBonds(),"proximity_bonding":options.proximity,"removed_hydrogens":options.remove_hydrogens}
    (output/"summary.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
