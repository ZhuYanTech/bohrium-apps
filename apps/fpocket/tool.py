import json
import shutil
import subprocess
from tempfile import TemporaryDirectory

import gzip
from pathlib import Path

LIMIT=50*1024*1024


def stage(field,folder,key):
    source=Path(field.get_full_path())
    compressed=source.suffix.lower()==".gz"
    extension=Path(source.stem).suffix.lower() if compressed else source.suffix.lower()
    if extension not in {".pdb",".ent",".cif",".mmcif"}:
        raise ValueError("Use PDB, ENT or mmCIF, optionally gzip-compressed.")
    reader=gzip.open if compressed else open
    with reader(source,"rb") as stream:
        data=stream.read(LIMIT+1)
    if not data or len(data)>LIMIT:
        raise ValueError("Each input must be nonempty and at most 50 MiB decompressed.")
    name=key+(".cif" if extension in {".cif",".mmcif"} else ".pdb")
    result=folder/name
    result.write_bytes(data)
    return result

def run(options, output):
    if options.max_radius<=options.min_radius:
        raise ValueError("The maximum radius must exceed the minimum radius.")
    output.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory() as temporary:
        folder=Path(temporary)
        source=stage(options.structure,folder,"structure")
        args=["/opt/native/fpocket","-f",source.name,"-m",str(options.min_radius),"-M",str(options.max_radius),
              "-i",str(options.min_spheres)]
        with (output/"fpocket.log").open("w",encoding="utf-8") as log:
            result=subprocess.run(args,cwd=folder,stdout=log,stderr=subprocess.STDOUT,timeout=600)
        if result.returncode:
            raise RuntimeError("Fpocket did not finish successfully. See fpocket.log.")
        native=folder/"structure_out"
        count=0
        if native.is_dir():
            shutil.copytree(native,output/"pockets",dirs_exist_ok=True)
            # Fpocket always writes one vertex file per pocket, even for mmCIF output.
            count=sum(1 for item in native.rglob("pocket*_vert.pqr") if item.is_file())
        (output/"summary.json").write_text(json.dumps({"pocket_coordinate_files":count,"output_created":native.is_dir()}),encoding="utf-8")
        if not native.is_dir():
            raise RuntimeError("Fpocket did not generate its native result directory. See fpocket.log.")
