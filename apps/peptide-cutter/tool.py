import csv
import re
from pathlib import Path

from pyteomics.parser import expasy_rules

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

COMMON = ("trypsin","lysc","arg-c","asp-n","chymotrypsin high specificity","chymotrypsin low specificity",
          "glutamyl endopeptidase","pepsin ph1.3","pepsin ph2.0","proteinase k","thermolysin","cnbr","enterokinase","thrombin")


def run(options, output):
    available={name:re.compile(rule) for name,rule in expasy_rules.items() if not name.endswith("_exception")}
    names=list(available)
    if options.rules=="common":
        names=[name for name in COMMON if name in available]
    elif options.rules=="custom":
        names=list(dict.fromkeys(s.strip().lower() for s in options.names.split(",") if s.strip()))
        if not names or any(name not in available for name in names):
            raise ValueError("Enter comma-separated Pyteomics rule names. Available: "+", ".join(available))
    output.mkdir(parents=True,exist_ok=True)
    (output/"rules.txt").write_text("\n".join(available)+"\n",encoding="utf-8")
    with (output/"cleavage_sites.csv").open("w",encoding="utf-8",newline="") as raw, \
         (output/"cleavage_summary.csv").open("w",encoding="utf-8",newline="") as summary:
        sites=csv.writer(raw)
        counts=csv.writer(summary)
        sites.writerow(("sequence","enzyme_rule","cut_after_position"))
        counts.writerow(("sequence","enzyme_rule","sites"))
        for name, seq in proteins(options):
            for rule in names:
                positions=sorted({m.end() for m in available[rule].finditer(seq) if 0<m.end()<len(seq)})
                sites.writerows((name,rule,pos) for pos in positions)
                counts.writerow((name,rule,len(positions)))
