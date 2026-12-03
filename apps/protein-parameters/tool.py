import csv
from collections import Counter
from pathlib import Path

from Bio.SeqUtils.ProtParam import ProteinAnalysis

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
    with (output/"parameters.csv").open("w",encoding="utf-8",newline="") as combined, \
         (output/"composition.csv").open("w",encoding="utf-8",newline="") as composition:
        parameters = csv.writer(combined)
        residues = csv.writer(composition)
        parameters.writerow(["sequence","length","molecular_weight_da","isoelectric_point","extinction_reduced","extinction_oxidized",
                             "aromaticity","instability_index","gravy","aliphatic_index"])
        residues.writerow(["sequence","residue","count"])
        for name, seq in proteins(options):
            values = ProteinAnalysis(seq)
            counts = Counter(seq)
            reduced, oxidized = values.molar_extinction_coefficient()
            aliphatic = 100*(counts["A"]+2.9*counts["V"]+3.9*(counts["I"]+counts["L"]))/len(seq)
            parameters.writerow([name,len(seq),values.molecular_weight(),values.isoelectric_point(),reduced,oxidized,
                                 values.aromaticity(),values.instability_index(),values.gravy(),aliphatic])
            residues.writerows((name,residue,counts[residue]) for residue in STANDARD)
