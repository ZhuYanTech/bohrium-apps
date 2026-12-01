import csv
import json
import math
import re
from pathlib import Path
from statistics import mean
from urllib.request import urlopen

import matplotlib
from Bio.Data.PDBData import protein_letters_3to1_extended
from Bio.PDB import PDBParser, is_aa
from Bio.SeqUtils import ProtParamData

matplotlib.use("Agg")
from matplotlib import pyplot as plt

MAX_FILE_BYTES = 50 * 1024 * 1024
UNSCORED = frozenset("UOJ")
SCALE_CODES = (
    "Eisenberg", "Sweet", "Fauchere", "AbrahamLeo", "Roseman", "Rose", "Miyazawa",
    "BlackMould", "Aboderin", "Wilson", "Cowan3.4", "Cowan7.5", "Parker", "BullBreese", "Guy"
)
SCALES = {key: ProtParamData.gravy_scales[key] for key in SCALE_CODES} | {
    "Janin": ProtParamData.ja, "HoppWoods": ProtParamData.hw
}
HYDROPHILIC = {"HoppWoods", "Parker", "BullBreese", "Guy"}


def parse_fasta(text):
    rows = []
    name = None
    sequence = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith(">"):
            if name is not None:
                rows.append((name, "".join(sequence)))
            name = line[1:].strip()
            if not name:
                raise ValueError("FASTA headers must include an identifier.")
            sequence = []
        else:
            if name is None:
                name = "Sequence_1"
            sequence.append(re.sub(r"[\s0-9]+", "", line).upper())
    if name is not None:
        rows.append((name, "".join(sequence)))
    return rows


def read_proteins(text, upload, pdb_id):
    if sum(map(bool, (text.strip(), upload, pdb_id.strip()))) != 1:
        raise ValueError("Provide a sequence, a file, or a PDB identifier.")
    if upload:
        if upload.stat().st_size > MAX_FILE_BYTES:
            raise ValueError("The uploaded file exceeds 50 MiB.")
        if upload.suffix.lower() == ".pdb":
            models = PDBParser(QUIET=True).get_structure("input", upload).get_models()
            model = next(models, None)
            if model is None:
                raise ValueError("The PDB file does not have a structure model.")
            rows = []
            for chain in model:
                sequence = "".join(
                    protein_letters_3to1_extended.get(residue.resname.upper(), "X")
                    for residue in chain
                    if is_aa(residue, standard=False)
                    or (residue.resname == "UNK" and residue.has_id("CA"))
                )
                if sequence:
                    rows.append((f"{upload.stem}_{chain.id}", sequence))
            return rows
        return parse_fasta(upload.read_text(encoding="utf-8-sig"))

    if not pdb_id.strip():
        return parse_fasta(text)
    key = pdb_id.strip().upper()
    if not re.fullmatch(r"[0-9][A-Z0-9]{3}", key):
        raise ValueError("Expected one four-character RCSB PDB identifier.")
    with urlopen(f"https://www.rcsb.org/fasta/entry/{key}/display", timeout=25) as stream:
        data = stream.read(MAX_FILE_BYTES + 1)
    if len(data) > MAX_FILE_BYTES:
        raise ValueError("The fetched FASTA exceeds 50 MiB.")
    return parse_fasta(data.decode("utf-8"))


def make_profiles(rows, window, scale, output: Path):
    if not (5 <= window <= 21 and window % 2):
        raise ValueError("Use an odd window from 5 through 21.")
    table = SCALES[scale]
    baseline = 0 if min(table.values()) < 0 < max(table.values()) else mean(table.values())
    residue_scores = table | {
        "B": mean((table["D"], table["N"])),
        "Z": mean((table["E"], table["Q"])),
        "X": mean(table.values()),
    }
    direction = "hydrophilic" if scale in HYDROPHILIC else "hydrophobic"
    warnings, results = [], []
    for name, raw in rows:
        sequence = raw.translate(str.maketrans("", "", "*-."))
        if sequence != raw:
            warnings.append(f"{name}: stop or gap symbols were removed.")
        invalid = set(sequence) - residue_scores.keys() - UNSCORED
        if invalid:
            raise ValueError(f"{name}: unexpected symbols {', '.join(sorted(invalid))}.")
        if len(sequence) < window:
            warnings.append(f"{name}: shorter than the selected window.")
            continue
        if set(sequence) <= set("ACGTUN"):
            warnings.append(f"{name}: the sequence resembles nucleotide input.")
        missing = sorted(set(sequence) & UNSCORED)
        if missing:
            warnings.append(f"{name}: no scale value for {', '.join(missing)}.")
        points = []
        for start in range(len(sequence) - window + 1):
            scores = [residue_scores[aa] for aa in sequence[start:start + window] if aa in residue_scores]
            if scores:
                center = start + window // 2
                points.append((center + 1, sequence[center], mean(scores), len(scores)))
        if not points:
            warnings.append(f"{name}: no window had a scored residue.")
            continue
        results.append((name, sequence, points))
    if not results:
        raise ValueError("No sequence yielded a hydrophobicity profile. " + " ".join(warnings))

    output.mkdir(parents=True, exist_ok=True)
    with (output / "profile.csv").open("w", encoding="utf-8", newline="") as point_file, (
        output / "summary.csv"
    ).open("w", encoding="utf-8", newline="") as summary_file:
        points_csv, summary = csv.writer(point_file), csv.writer(summary_file)
        points_csv.writerow(["sequence_id", "position", "residue", "mean_score", "scored_residues"])
        summary.writerow(["sequence_id", "length", "window", "scale", "baseline", "higher_values",
                          "mean", "min", "max", "plot"])
        for index, (name, sequence, points) in enumerate(results, 1):
            points_csv.writerows((name, position, residue, score, count)
                                 for position, residue, score, count in points)
            values = [point[2] for point in points]
            plot = f"profile_{index:03d}.png"
            summary.writerow([name, len(sequence), window, scale, baseline, direction, mean(values),
                              min(values), max(values), plot])
            chart, axes = plt.subplots(figsize=(9, 3.8), layout="constrained")
            positions = range(points[0][0], points[-1][0] + 1)
            indexed = {point[0]: point[2] for point in points}
            axes.plot(positions, [indexed.get(position, math.nan) for position in positions],
                      color="#006b70", marker="." if len(points) == 1 else None)
            axes.axhline(baseline, color="#697176", linewidth=0.8)
            axes.set(title=f"{scale} (window {window})", xlabel="Residue position",
                     ylabel=f"Mean score (higher: {direction})")
            chart.savefig(output / plot, dpi=150)
            plt.close(chart)
    with (output / "scale.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["residue", "score"])
        writer.writerows(sorted(residue_scores.items()))
    (output / "run.json").write_text(json.dumps({
        "input_records": len(rows), "profiles": len(results), "warnings": warnings,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
