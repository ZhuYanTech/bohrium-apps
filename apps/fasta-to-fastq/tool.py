import json
import random
import re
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

def run(options, output):
    entries = read_sequences(read_input(options), plain=False)
    rng = random.Random(options.seed)
    fixed = {"high":40, "medium":20, "low":10, "custom":options.custom}
    output.mkdir(parents=True, exist_ok=True)
    passed = skipped = 0
    with (output/"sequences.fastq").open("w",encoding="utf-8") as stream:
        for label, sequence in entries:
            if not re.fullmatch(r"[A-Za-z]+", sequence):
                skipped += 1
                continue
            length = len(sequence)
            if options.method == "random":
                quality = "".join(chr(rng.randint(0,40)+33) for _ in sequence)
            elif options.method == "declining":
                quality = "".join(chr(round(40-30*i/max(1,length-1))+33) for i in range(length))
            else:
                quality = chr(fixed[options.method]+33)*length
            stream.write(f"@{label}\n{sequence.upper()}\n+\n{quality}\n")
            passed += 1
    report = {"synthetic_quality":True, "encoding":"Phred+33", "method":options.method, "exported":passed, "skipped":skipped}
    (output/"summary.json").write_text(json.dumps(report, indent=2),encoding="utf-8")
    if not passed:
        raise ValueError("No valid FASTA records to convert.")
