import json
import re
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

DNA=set("ACGTRYSWKMBDHVN?-.")


def guess_type(alignment):
    tail=set()
    for line in alignment.splitlines():
        if not line.startswith(">"):
            tail.update(line.strip().upper().replace(" ",""))
    if tail and tail<=set("01?-."):
        return "binary"
    return "dna" if tail and tail<=DNA else "protein"


def run(options, output):
    source=Path(options.alignment.get_full_path())
    if not 0<source.stat().st_size<=50*1024*1024:
        raise ValueError("The alignment must be nonempty and at most 50 MiB.")
    text=source.read_text(encoding="utf-8-sig")
    data=options.data
    if data=="auto":
        if not text.lstrip().startswith(">") and not options.model.strip():
            raise ValueError("Choose the type or model explicitly for PHYLIP.")
        data=guess_type(text)
    model=options.model.strip() or {"dna":"GTR+G","protein":"LG+G","binary":"BIN+G"}[data]
    if not re.fullmatch(r"[A-Za-z0-9+{}.(),/_-]{1,100}",model) or "/" in model or model.startswith("-"):
        raise ValueError("Provide a supported inline model expression.")
    if (options.input_tree is None) != (options.mode!="evaluate"):
        raise ValueError("Provide a tree only for evaluate mode.")
    output.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory() as work:
        work=Path(work)
        (work/"alignment.txt").write_text(text,encoding="utf-8")
        args=["/opt/native/raxml-ng","--"+options.mode,"--msa","alignment.txt","--model",model,
              "--threads","1","--seed",str(options.seed),"--prefix","result"]
        if options.mode=="all":
            args.extend(("--bs-trees",str(options.replicates)))
        if options.input_tree:
            tree=Path(options.input_tree.get_full_path())
            if not 0<tree.stat().st_size<=2*1024*1024:
                raise ValueError("The tree is empty or exceeds 2 MiB.")
            shutil.copyfile(tree,work/"input.nwk")
            args.extend(("--tree","input.nwk"))
        with (output/"execution.log").open("w",encoding="utf-8") as log:
            response=subprocess.run(args,cwd=work,stdout=log,stderr=subprocess.STDOUT,timeout=1800)
        for result in work.glob("result.raxml.*"):
            if result.is_file():
                shutil.copyfile(result,output/result.name)
        (output/"settings.json").write_text(json.dumps({"mode":options.mode,"model":model,"data":data}),encoding="utf-8")
        if response.returncode:
            raise RuntimeError("RAxML-NG did not finish successfully. See execution.log.")
