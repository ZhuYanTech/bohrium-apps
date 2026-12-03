import csv
import json
import re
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
    mapping=options.mapping.strip()
    if mapping and not re.fullmatch(r"[A-Za-z0-9*]{0,24}:[A-Za-z0-9]{1,24}",mapping):
        raise ValueError("Expected a model-to-reference chain map such as AB:HL.")
    output.mkdir(parents=True,exist_ok=True)
    result_path=output.resolve()/"dockq.json"
    with TemporaryDirectory() as folder:
        folder=Path(folder)
        model=stage(options.model,folder,"model")
        reference=stage(options.native,folder,"reference")
        cmd=["DockQ",str(model),str(reference),"--n_cpu","1","--allowed_mismatches",str(options.mismatches),"--json",str(result_path)]
        if mapping:
            cmd.extend(("--mapping",mapping))
        if options.mode=="peptide":
            cmd.append("--capri_peptide")
        elif options.mode=="small-molecule":
            cmd.append("--small_molecule")
        if options.no_align:
            cmd.append("--no_align")
        with (output/"dockq.log").open("w",encoding="utf-8") as stream:
            process=subprocess.run(cmd,cwd=folder,stdout=stream,stderr=subprocess.STDOUT,timeout=900)
        if process.returncode or not result_path.is_file():
            raise RuntimeError("DockQ could not evaluate the input. See dockq.log.")
    data=json.loads(result_path.read_text(encoding="utf-8"))
    with (output/"summary.csv").open("w",encoding="utf-8",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("global_dockq","interfaces"))
        writer.writerow((data.get("GlobalDockQ"),len(data.get("best_result",{}))))
