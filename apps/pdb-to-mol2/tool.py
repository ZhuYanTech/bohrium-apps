import subprocess
from tempfile import TemporaryDirectory
from pathlib import Path

def checked_file(field):
    from pathlib import Path
    path = Path(field.get_full_path())
    if not 0 < path.stat().st_size <= 50*1024*1024:
        raise ValueError("File must be nonempty and at most 50 MiB.")
    return path

def run(options, output):
    if (options.structure is None) == (not options.text.strip()):
        raise ValueError("Use either one file or pasted PDB text.")
    text=checked_file(options.structure).read_text(encoding="utf-8") if options.structure else options.text
    lines=text.splitlines()
    count=sum(row.startswith(("ATOM  ","HETATM")) for row in lines)
    if not 1<=count<=20000 or sum(line.startswith("MODEL ") for line in lines)>1:
        raise ValueError("Use one PDB model of 1–20000 atoms.")
    output.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory() as work:
        source=Path(work)/"input.pdb"
        source.write_text(text.rstrip()+"\n",encoding="utf-8")
        target=output/"converted.mol2"
        with (output/"conversion.log").open("w",encoding="utf-8") as log:
            result=subprocess.run(["obabel","-ipdb",str(source),"-omol2","-O",str(target)],stdout=log,stderr=subprocess.STDOUT,timeout=120)
        if result.returncode or not target.is_file() or target.stat().st_size==0:
            raise RuntimeError("Conversion failed. See conversion.log.")
