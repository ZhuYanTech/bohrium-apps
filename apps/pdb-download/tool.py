import json
import re
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

LIMIT=100*1024*1024


def prepare_urls(entry, archive):
    if archive=="rcsb":
        return {"pdb":f"https://files.rcsb.org/download/{entry}.pdb", "cif":f"https://files.rcsb.org/download/{entry}.cif",
                "fasta":f"https://www.rcsb.org/fasta/entry/{entry}/display"}
    label=entry.lower()
    return {"pdb":f"https://www.ebi.ac.uk/pdbe/entry-files/download/pdb{label}.ent",
            "cif":f"https://www.ebi.ac.uk/pdbe/entry-files/download/{label}.cif"}


def run(options, output):
    entry=options.entry.strip().upper()
    if not re.fullmatch(r"[0-9][A-Z0-9]{3}",entry):
        raise ValueError("Provide a four-character PDB accession beginning with a digit.")
    urls=prepare_urls(entry,options.archive)
    if options.format=="fasta":
        urls={"fasta":prepare_urls(entry,"rcsb")["fasta"]}
    elif options.format!="all":
        urls={options.format:urls[options.format]}
    output.mkdir(parents=True,exist_ok=True)
    report={}
    for format_name,url in urls.items():
        try:
            with urlopen(url,timeout=35) as response:
                data=response.read(LIMIT+1)
            if not data or len(data)>LIMIT or data.lstrip().startswith((b"<html",b"<!DOCTYPE",b"<?xml")):
                raise ValueError("Response did not contain a supported file within 100 MiB.")
            filename=f"{entry}.{format_name}"
            (output/filename).write_bytes(data)
            report[format_name]={"status":"downloaded","file":filename,"bytes":len(data)}
        except (HTTPError,URLError,TimeoutError,ValueError) as error:
            report[format_name]={"status":"unavailable","error":str(error)}
    (output/"summary.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    if not any(item["status"]=="downloaded" for item in report.values()):
        raise RuntimeError("The archive did not provide a downloadable file. See summary.json.")
