import gzip
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

LIMIT=50*1024*1024


def prepare(field, folder, label):
    original=Path(field.get_full_path())
    compressed=original.suffix.lower()==".gz"
    suffix=Path(original.stem).suffix.lower() if compressed else original.suffix.lower()
    if suffix not in {".pdb",".ent",".cif",".mmcif"}:
        raise ValueError("Expected PDB, ENT or mmCIF, optionally gzip-compressed.")
    opener=gzip.open if compressed else open
    with opener(original,"rb") as source:
        data=source.read(LIMIT+1)
    if not data or len(data)>LIMIT:
        raise ValueError("Each structure must be nonempty and at most 50 MiB decompressed.")
    target=folder/(label+(".cif" if suffix in {".cif",".mmcif"} else ".pdb"))
    target.write_bytes(data)
    return target


def run(options, output):
    output.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory() as temporary:
        folder=Path(temporary)
        source=prepare(options.mobile,folder,"mobile")
        target=prepare(options.reference,folder,"reference")
        args=["/opt/native/USalign",str(source),str(target),"-m",str(output/"transform.txt")]
        if options.mode=="complex":
            args.extend(("-mm","1","-ter","0"))
        if options.molecule!="auto":
            args.extend(("-mol",options.molecule))
        if options.fast:
            args.append("-fast")
        with (output/"alignment.txt").open("w",encoding="utf-8") as log:
            result=subprocess.run(args,cwd=folder,stdout=log,stderr=subprocess.STDOUT,timeout=900)
        if result.returncode or not (output/"transform.txt").is_file():
            raise RuntimeError("US-align did not produce a transformation. See alignment.txt.")
