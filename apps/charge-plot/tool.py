import csv
import json
import re
from pathlib import Path
from urllib.request import urlopen

import matplotlib
from Bio import __version__ as biopython_version
from Bio.Data.PDBData import protein_letters_3to1_extended
from Bio.PDB import PDBParser, is_aa
from Bio.SeqUtils.IsoelectricPoint import IsoelectricPoint

matplotlib.use("Agg")
from matplotlib import pyplot as plt

MAX_UPLOAD_BYTES = 1_000_000
MAX_RECORDS = 100
AMINO_ACIDS = set("ACDEFGHIKLMNPQRSTVWYacdefghiklmnpqrstvwy")


def parse_sequences(text: str) -> list[tuple[str, str]]:
    rows = []
    name = None
    lines = []
    for raw in text.removeprefix("\ufeff").splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith(">"):
            if name is not None:
                rows.append((name, "".join(lines)))
            name = line[1:].strip()
            if not name:
                raise ValueError("Every FASTA record must have a nonempty header.")
            lines = []
        else:
            if name is None:
                name = "Sequence_1"
            lines.append("".join(line.split()))
    if name is not None:
        rows.append((name, "".join(lines)))
    return rows


def read_proteins(text: str, upload: Path | None, pdb_id: str) -> list[tuple[str, str]]:
    pdb_id = pdb_id.strip().upper()
    if sum(map(bool, (text.strip(), upload, pdb_id))) != 1:
        raise ValueError("Provide one input: sequence text, an uploaded file, or a PDB identifier.")
    if upload:
        if upload.stat().st_size > MAX_UPLOAD_BYTES:
            raise ValueError("The uploaded file exceeds 1 MB.")
        if upload.suffix.lower() == ".pdb":
            models = PDBParser(QUIET=True).get_structure("input", upload).get_models()
            model = next(models, None)
            if model is None:
                raise ValueError("The PDB file has no model.")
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
        return parse_sequences(upload.read_text(encoding="utf-8-sig"))
    if not pdb_id:
        return parse_sequences(text)
    if not re.fullmatch(r"[0-9][A-Z0-9]{3}", pdb_id):
        raise ValueError("Enter a four-character RCSB PDB identifier.")
    with urlopen(f"https://www.rcsb.org/fasta/entry/{pdb_id}/display", timeout=25) as response:
        data = response.read(MAX_UPLOAD_BYTES + 1)
    if len(data) > MAX_UPLOAD_BYTES:
        raise ValueError("The fetched FASTA exceeds 1 MB.")
    return parse_sequences(data.decode("utf-8"))


def estimate_pi(model: IsoelectricPoint) -> float | None:
    low, high = 0.0, 14.0
    if model.charge_at_pH(low) < 0.0 or model.charge_at_pH(high) > 0.0:
        return None
    while high - low > 0.01:
        midpoint = (low + high) / 2
        if model.charge_at_pH(midpoint) > 0.0:
            low = midpoint
        else:
            high = midpoint
    return (low + high) / 2


def plot_series(points: list[tuple[float, float]], pi: float | None, base: Path) -> None:
    ph_values, charges = zip(*points)
    figure, axes = plt.subplots(figsize=(8, 4.5), layout="constrained")
    axes.plot(ph_values, charges, color="#136778", linewidth=2)
    axes.fill_between(ph_values, 0, charges, color="#72bbc3", alpha=0.28)
    axes.axhline(0, color="#2a3440", linewidth=0.8)
    if pi is not None:
        axes.axvline(pi, color="#a03951", linestyle="--", label=f"pI = {pi:.2f}")
        axes.legend(loc="best")
    axes.set(xlim=(0, 14), title="Estimated protein net charge", xlabel="pH", ylabel="Net charge (e)")
    axes.grid(axis="y", alpha=0.2)
    figure.savefig(base.with_suffix(".png"), dpi=160)
    figure.savefig(base.with_suffix(".svg"))
    plt.close(figure)


def write_profiles(rows: list[tuple[str, str]], output: Path) -> None:
    if not rows:
        raise ValueError("No protein sequences were found.")
    if len(rows) > MAX_RECORDS:
        raise ValueError("Up to 100 sequences can be plotted in one job.")
    profiles = []
    ph_values = [step / 10 for step in range(141)]
    for index, (name, sequence) in enumerate(rows, 1):
        if not sequence or set(sequence) - AMINO_ACIDS:
            raise ValueError(f"Record {index}: use a nonempty sequence with the 20 standard amino acids.")
        model = IsoelectricPoint(sequence.upper())
        pi = estimate_pi(model)
        points = [(ph, model.charge_at_pH(ph)) for ph in ph_values]
        profiles.append((name, len(sequence), pi, model.charge_at_pH(7.0), points))

    output.mkdir(parents=True, exist_ok=True)
    with (output / "summary.csv").open("w", newline="", encoding="utf-8") as summary_file, (
        output / "charge.csv"
    ).open("w", newline="", encoding="utf-8") as charge_file:
        summary = csv.writer(summary_file)
        data = csv.writer(charge_file)
        summary.writerow(("record", "sequence_id", "length", "pi", "charge_at_ph_7", "plot"))
        data.writerow(("record", "sequence_id", "ph", "estimated_net_charge"))
        for index, (name, length, pi, neutral_charge, points) in enumerate(profiles, 1):
            plot_name = f"charge_{index:03d}"
            summary.writerow((index, name, length, pi, neutral_charge, plot_name))
            data.writerows((index, name, ph, charge) for ph, charge in points)
            plot_series(points, pi, output / plot_name)

    meta = {"biopython_version": biopython_version, "record_count": len(profiles), "model": "Bjellqvist"}
    (output / "run.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
