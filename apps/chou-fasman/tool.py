import csv
import io
import json
import math
import re
from itertools import groupby
from pathlib import Path
from urllib.request import urlopen

# Conformational propensities times 100 and four positional turn frequencies.
PROPENSITIES = {
    "A": (142, 83, 66, .060, .076, .035, .058),
    "R": (98, 93, 95, .070, .106, .099, .085),
    "N": (67, 89, 156, .161, .083, .191, .091),
    "D": (101, 54, 146, .147, .110, .179, .081),
    "C": (70, 119, 119, .149, .050, .117, .128),
    "Q": (111, 110, 98, .074, .098, .037, .098),
    "E": (151, 37, 74, .056, .060, .077, .064),
    "G": (57, 75, 156, .102, .085, .190, .152),
    "H": (100, 87, 95, .140, .047, .093, .054),
    "I": (108, 160, 47, .043, .034, .013, .056),
    "L": (121, 130, 59, .061, .025, .036, .070),
    "K": (116, 74, 101, .055, .115, .072, .095),
    "M": (145, 105, 60, .068, .082, .014, .055),
    "F": (113, 138, 60, .059, .041, .065, .065),
    "P": (57, 55, 152, .102, .301, .034, .068),
    "S": (77, 75, 143, .120, .139, .125, .106),
    "T": (83, 119, 96, .086, .108, .065, .079),
    "W": (108, 137, 96, .077, .013, .064, .167),
    "Y": (69, 147, 114, .082, .065, .114, .125),
    "V": (106, 170, 50, .062, .048, .028, .053),
}
HELIX_CLASSES = dict.fromkeys("AELM", "H") | dict.fromkeys("FIKQVW", "h") | dict.fromkeys(
    "DH", "I"
) | dict.fromkeys("CRST", "i") | dict.fromkeys("NY", "b") | dict.fromkeys("GP", "B")
SHEET_CLASSES = dict.fromkeys("IVY", "H") | dict.fromkeys("CFLMQTW", "h") | dict.fromkeys(
    "AHNR", "i"
) | dict.fromkeys("GKS", "b") | dict.fromkeys("DEP", "B")
MAX_FILE_BYTES = 50 * 1024 * 1024
MAX_DETAIL_BYTES = 4 * 1024 * 1024


def bounded_text(stream):
    data = stream.read(MAX_FILE_BYTES + 1)
    if len(data) > MAX_FILE_BYTES:
        raise ValueError("Input text exceeds 50 MiB.")
    return data.decode("utf-8-sig")


def parse_fasta(text):
    records = []
    name = None
    sequence_lines = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith(">"):
            if name is not None:
                records.append((name, "".join(sequence_lines)))
            name = line[1:].strip()
            if not name:
                raise ValueError("FASTA headers must include an identifier.")
            sequence_lines = []
        else:
            if name is None:
                name = "Sequence_1"
            sequence_lines.append(re.sub(r"\s+", "", line).upper())
    if name is not None:
        records.append((name, "".join(sequence_lines)))
    for name, sequence in records:
        invalid = set(sequence) - PROPENSITIES.keys()
        if not sequence or invalid:
            raise ValueError(f"{name}: use only the 20 standard amino-acid letters.")
    if not records:
        raise ValueError("No protein sequence was supplied.")
    return records


def read_proteins(text, upload, pdb_ids):
    if sum(map(bool, (text.strip(), upload, pdb_ids.strip()))) != 1:
        raise ValueError("Provide exactly one of text, a file, or RCSB PDB identifiers.")
    if upload:
        with upload.open("rb") as stream:
            return parse_fasta(bounded_text(stream))
    if not pdb_ids.strip():
        return parse_fasta(text)
    identifiers = list(dict.fromkeys(re.split(r"[,\s]+", pdb_ids.strip().upper())))
    if len(identifiers) > 10 or any(not re.fullmatch(r"[0-9][A-Z0-9]{3}", key) for key in identifiers):
        raise ValueError("Provide up to ten four-character PDB identifiers.")
    records = []
    for key in identifiers:
        with urlopen(f"https://www.rcsb.org/fasta/entry/{key}/display", timeout=25) as stream:
            records.extend(parse_fasta(bounded_text(stream)))
    return records


def cumulative(values):
    prefix = [0]
    for value in values:
        prefix.append(prefix[-1] + value)
    return prefix


def regions(sequence, own, other, classes, width, required, threshold, is_helix):
    forming = cumulative(classes[aa] in {"H", "h"} for aa in sequence)
    count = len(sequence)
    candidates = []
    for start in range(count - width + 1):
        end = start + width
        if candidates and end <= candidates[-1][1]:
            continue
        if forming[end] - forming[start] < required:
            continue
        left, right = start, end
        while left > 0 and own[left + 3] - own[left - 1] >= 400:
            left -= 1
        while right < count and own[right + 1] - own[right - 3] >= 400:
            right += 1
        if candidates and left < candidates[-1][1]:
            left = candidates.pop()[0]
        candidates.append((left, right))

    accepted = []
    for left, right in candidates:
        # Split at late helix prolines, and require a nucleus in each segment.
        starts = [left]
        if is_helix:
            for position in range(left + 3, right):
                if sequence[position] == "P" and position >= starts[-1] + 3:
                    starts.append(position)
        for start, end in zip(starts, [*starts[1:], right]):
            if end - start < width:
                continue
            if not any(forming[i + width] - forming[i] >= required for i in range(start, end - width + 1)):
                continue
            if qualifies(start, end, own, other, width, threshold):
                accepted.append((start, end))
    return accepted


def qualifies(start, end, own, other, width, threshold):
    score = own[end] - own[start]
    return (
        end - start >= width
        and score > threshold * (end - start)
        and score > other[end] - other[start]
    )


def predict(sequence):
    values = [PROPENSITIES[aa] for aa in sequence]
    helix, sheet, turn = (cumulative(row[i] for row in values) for i in range(3))
    helices = regions(sequence, helix, sheet, HELIX_CLASSES, 6, 4, 103, True)
    sheets = regions(sequence, sheet, helix, SHEET_CLASSES, 5, 3, 105, False)
    states = ["C"] * len(sequence)
    for start, end in helices:
        states[start:end] = ["H"] * (end - start)
    for start, end in sheets:
        states[start:end] = ["E"] * (end - start)

    hi = si = 0
    while hi < len(helices) and si < len(sheets):
        h_start, h_end = helices[hi]
        s_start, s_end = sheets[si]
        start, end = max(h_start, s_start), min(h_end, s_end)
        if start < end and helix[end] - helix[start] >= sheet[end] - sheet[start]:
            states[start:end] = ["H"] * (end - start)
        if h_end <= s_end:
            hi += 1
        if s_end <= h_end:
            si += 1

    start = 0
    for label, run in groupby(states.copy()):
        end = start + sum(1 for _ in run)
        if label == "H" and not qualifies(start, end, helix, sheet, 6, 103):
            states[start:end] = ["C"] * (end - start)
        if label == "E" and not qualifies(start, end, sheet, helix, 5, 105):
            states[start:end] = ["C"] * (end - start)
        start = end

    windows = {}
    possible = []
    for start in range(len(sequence) - 3):
        end = start + 4
        h, e, t = (scores[end] - scores[start] for scores in (helix, sheet, turn))
        probability = math.prod(values[start + i][3 + i] for i in range(4))
        windows[start] = (h / 4, e / 4, t / 4, probability)
        if probability > 0.000075 and t > 400 and t > max(h, e):
            possible.append((probability, start))
    for probability, start in sorted(possible, key=lambda item: (-item[0], item[1])):
        if "T" not in states[start:start + 4]:
            states[start:start + 4] = ["T"] * 4
    return "".join(states), windows


def write_predictions(records, output: Path):
    output.mkdir(parents=True, exist_ok=True)
    detail_path = output / "residues.csv"
    detail_path.unlink(missing_ok=True)
    buffer = io.StringIO()
    details = csv.writer(buffer)
    details.writerow(["sequence_id", "position", "residue", "p_alpha", "p_beta", "p_turn",
                      "helix_class", "sheet_class", "mean_alpha4", "mean_beta4", "mean_turn4",
                      "turn_probability", "state"])
    detail_bytes = len(buffer.getvalue().encode("utf-8"))
    details_fit = True
    with (output / "predictions.csv").open("w", encoding="utf-8", newline="") as stream:
        summary = csv.writer(stream)
        summary.writerow(["sequence_id", "residues", "structure", "helix_pct", "sheet_pct",
                          "turn_pct", "coil_pct", "helix_runs", "sheet_runs", "turn_runs",
                          "helix_mean_length", "sheet_mean_length", "turn_mean_length"])
        for name, sequence in records:
            states, windows = predict(sequence)
            lengths = {label: [] for label in "HETC"}
            for label, run in groupby(states):
                lengths[label].append(sum(1 for _ in run))
            percentages = [100 * sum(lengths[label]) / len(sequence) for label in "HETC"]
            counts = [len(lengths[label]) for label in "HET"]
            means = [sum(lengths[label]) / len(lengths[label]) if lengths[label] else 0 for label in "HET"]
            summary.writerow([name, len(sequence), states, *percentages, *counts, *means])
            if not details_fit:
                continue
            for i, aa in enumerate(sequence):
                offset = buffer.tell()
                details.writerow([name, i + 1, aa, *PROPENSITIES[aa][:3], HELIX_CLASSES[aa],
                                  SHEET_CLASSES[aa], *windows.get(i, ("", "", "", "")), states[i]])
                end = buffer.tell()
                buffer.seek(offset)
                detail_bytes += len(buffer.read(end - offset).encode("utf-8"))
                if detail_bytes > MAX_DETAIL_BYTES:
                    details_fit = False
                    break
    if details_fit:
        detail_path.write_text(buffer.getvalue(), encoding="utf-8")
    (output / "run.json").write_text(json.dumps({
        "records": len(records), "residue_table_written": details_fit,
        "warning": None if details_fit else "Residue table exceeded 4 MiB and was omitted.",
    }, indent=2) + "\n", encoding="utf-8")
