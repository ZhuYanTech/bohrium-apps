import csv
from collections import Counter
from pathlib import Path

from Bio.SeqUtils.IsoelectricPoint import IsoelectricPoint

def read_input(options, field="sequence_file"):
    text = options.text
    upload = getattr(options, field)
    if upload is not None:
        if text.strip():
            raise ValueError("Choose a file or pasted text.")
        path = Path(upload.get_full_path())
        if path.stat().st_size > 50_000_000:
            raise ValueError("The file exceeds 50 MB.")
        text = path.read_text(encoding="utf-8-sig")
    if not text.strip() or len(text.encode("utf-8")) > 50_000_000:
        raise ValueError("Input must be nonempty and at most 50 MB.")
    return text

def read_sequences(text, plain=True):
    entries = []
    header = None
    chunks = []
    for value in text.splitlines():
        line = value.strip()
        if not line or line.startswith(("#", ";")):
            continue
        if line.startswith(">"):
            if header is None and chunks:
                raise ValueError("Place the FASTA header before the sequence.")
            if header is not None:
                entries.append((header, "".join(chunks)))
            header = line[1:].strip()
            chunks = []
        else:
            chunks.append("".join(line.split()))
    if header is not None:
        entries.append((header, "".join(chunks)))
    elif chunks and plain:
        entries.append(("Sequence", "".join(chunks)))
    if not entries or any(not name or not sequence for name, sequence in entries):
        raise ValueError("Use nonempty FASTA identifiers and sequences.")
    return entries
STANDARD = "ACDEFGHIKLMNPQRSTVWY"


def proteins(options):
    for label, seq in read_sequences(read_input(options)):
        seq = seq.upper()
        unusual = set(seq) - set(STANDARD)
        if unusual:
            raise ValueError(f"{label}: unsupported residue symbols {''.join(sorted(unusual))}.")
        yield label, seq

EMBOSS_ACID={"Cterm":3.6,"D":3.9,"E":4.1,"C":8.5,"Y":10.1}
EMBOSS_BASE={"Nterm":7.5,"H":6.5,"K":10.8,"R":12.5}


def emboss_charge(counts, ph):
    acid=sum(counts[x]/(1+10**(pka-ph)) for x,pka in EMBOSS_ACID.items())
    base=sum(counts[x]/(1+10**(ph-pka)) for x,pka in EMBOSS_BASE.items())
    return base-acid


def root(charge):
    lo,hi=0.0,14.0
    for _ in range(50):
        mid=(lo+hi)/2
        if charge(mid)>0:
            lo=mid
        else:
            hi=mid
    return (lo+hi)/2


def run(options, output):
    output.mkdir(parents=True,exist_ok=True)
    with (output/"isoelectric_points.csv").open("w",encoding="utf-8",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("sequence","length","scale","pI","charge_at_pH_7"))
        for name,seq in proteins(options):
            if options.scale=="emboss":
                counts=Counter(seq)
                counts.update({"Cterm":1,"Nterm":1})
                charge=lambda ph: emboss_charge(counts,ph)
            else:
                charge=IsoelectricPoint(seq).charge_at_pH
            writer.writerow((name,len(seq),options.scale,round(root(charge),5),round(charge(7),5)))
