import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

OPTIONS={
    "auto":["--auto"], "fft-ns-2":["--retree","2","--maxiterate","0"],
    "g-ins-i":["--globalpair","--maxiterate","1000"], "l-ins-i":["--localpair","--maxiterate","1000"],
    "e-ins-i":["--genafpair","--maxiterate","1000"],
}


def run(options, output):
    text=options.fasta_text
    if options.fasta_file:
        if text.strip():
            raise ValueError("Provide pasted FASTA or a file.")
        p=Path(options.fasta_file.get_full_path())
        if p.stat().st_size>50*1024*1024:
            raise ValueError("File exceeds 50 MiB.")
        text=p.read_text(encoding="utf-8-sig")
    count=sum(line.startswith(">") for line in text.splitlines())
    if not 2<=count<=1000:
        raise ValueError("Provide between two and 1000 FASTA records.")
    if options.reverse!="off" and options.sequence_type=="protein":
        raise ValueError("Direction adjustment only applies to nucleotide input.")
    args=["mafft","--thread","1",*OPTIONS[options.method]]
    if options.sequence_type!="auto":
        args.append("--amino" if options.sequence_type=="protein" else "--nuc")
    if options.reverse!="off":
        args.append("--adjustdirection" if options.reverse=="fast" else "--adjustdirectionaccurately")
    if options.order=="aligned":
        args.append("--reorder")
    if options.format=="clustal":
        args.append("--clustalout")
    output.mkdir(parents=True,exist_ok=True)
    destination=output/("aligned.aln" if options.format=="clustal" else "aligned.fasta")
    with TemporaryDirectory() as temporary:
        source=Path(temporary)/"input.fasta"
        source.write_text(text.strip()+"\n",encoding="utf-8")
        with destination.open("w",encoding="utf-8") as alignment, (output/"mafft.log").open("w",encoding="utf-8") as log:
            result=subprocess.run([*args,str(source)],stdout=alignment,stderr=log,timeout=1800)
    if result.returncode or not destination.stat().st_size:
        raise RuntimeError("MAFFT could not produce an alignment. See mafft.log.")
