import csv
from collections import Counter
from pathlib import Path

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

def run(options, output):
    output.mkdir(parents=True, exist_ok=True)
    with (output/"composition.csv").open("w",encoding="utf-8",newline="") as stream:
        csv_table = csv.writer(stream)
        fields = ["sequence","length","residue","count"]
        if options.percentage:
            fields.append("percentage")
        csv_table.writerow(fields)
        for name, seq in proteins(options):
            counts = Counter(seq)
            for residue in STANDARD:
                count = counts[residue]
                row = [name,len(seq),residue,count]
                if options.percentage:
                    row.append(round(100*count/len(seq),6))
                csv_table.writerow(row)
