import csv
import json
from collections import Counter
from pathlib import Path

from Bio import __version__ as biopython_version
from Bio.SeqUtils.ProtParam import ProteinAnalysis

AMINO_ACIDS = set("ACDEFGHIKLMNPQRSTVWYacdefghiklmnpqrstvwy")
RESULT_COLUMNS = (
    "sequence_id",
    "sequence_length",
    "instability_index",
    "instability_classification",
    "aliphatic_index",
    "gravy",
    "aromaticity",
    "estimated_net_charge",
    "charge_ph",
    "charged_residue_fraction",
)


def read_sequences(text: str, upload: Path | None) -> list[tuple[str, str]]:
    if upload and text.strip():
        raise ValueError("Provide either pasted protein sequence or one file.")
    if upload:
        text = upload.read_text(encoding="utf-8-sig")
    lines = [line.strip() for line in text.removeprefix("\ufeff").splitlines() if line.strip()]
    if not lines:
        raise ValueError("Provide at least one protein sequence.")
    if not lines[0].startswith(">"):
        return [("Sequence_1", "".join("".join(lines).split()))]

    records = []
    header = None
    sequence_lines = []
    for line in lines:
        if line.startswith(">"):
            if header is not None:
                records.append((header, "".join("".join(sequence_lines).split())))
            header = line[1:].strip()
            if not header:
                raise ValueError(f"Record {len(records) + 1}: FASTA header is empty.")
            sequence_lines = []
        else:
            sequence_lines.append(line)
    records.append((header, "".join("".join(sequence_lines).split())))
    return records


def analyze_record(name: str, sequence: str, ph: float, record_number: int) -> dict:
    if len(sequence) < 2:
        raise ValueError(f"Record {record_number}: at least two residues are required.")
    invalid = sorted(set(sequence) - AMINO_ACIDS)
    if invalid:
        raise ValueError(f"Record {record_number}: unsupported amino acid(s) {invalid!r}.")

    sequence = sequence.upper()
    counts = Counter(sequence)
    length = len(sequence)
    analysis = ProteinAnalysis(sequence)
    instability_index = analysis.instability_index()
    aliphatic_index = 100 * (counts["A"] + 2.9 * counts["V"] + 3.9 * (counts["I"] + counts["L"])) / length
    return {
        "sequence_id": name,
        "sequence_length": length,
        "instability_index": instability_index,
        "instability_classification": "Stable" if instability_index < 40 else "Unstable",
        "aliphatic_index": aliphatic_index,
        "gravy": analysis.gravy(),
        "aromaticity": analysis.aromaticity(),
        "estimated_net_charge": analysis.charge_at_pH(ph),
        "charge_ph": ph,
        "charged_residue_fraction": sum(counts[residue] for residue in "KRHDE") / length,
    }


def run_analysis(text: str, upload: Path | None, ph: float, output_dir: Path) -> None:
    records = read_sequences(text, upload)
    results = [
        analyze_record(name, sequence, ph, index)
        for index, (name, sequence) in enumerate(records, 1)
    ]
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "stability.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=RESULT_COLUMNS)
        writer.writeheader()
        writer.writerows(results)
    meta = {"biopython_version": biopython_version, "record_count": len(results), "charge_ph": ph}
    (output_dir / "run.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
