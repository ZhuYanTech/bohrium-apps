import csv
from pathlib import Path

import PeptideBuilder
from Bio.PDB import PDBIO

AMINO_ACIDS = set("ACDEFGHIKLMNPQRSTVWYacdefghiklmnpqrstvwy")
MAX_RESIDUES = 30
MAX_UPLOAD_BYTES = 1_000_000
OXT_LENGTH = 1.23
PRESET_ANGLES = {"alpha-helix": (-60.0, -40.0), "beta-strand": (-120.0, 140.0)}


def read_sequence(text: str, upload: Path | None) -> tuple[str, str]:
    if upload and text.strip():
        raise ValueError("Provide either pasted sequence or one file.")
    if upload:
        if upload.stat().st_size > MAX_UPLOAD_BYTES:
            raise ValueError("The uploaded file exceeds 1 MB.")
        text = upload.read_text(encoding="utf-8-sig")

    lines = [line.strip() for line in text.removeprefix("\ufeff").splitlines() if line.strip()]
    if not lines:
        raise ValueError("Provide one short peptide sequence.")
    label = "Sequence_1"
    if lines[0].startswith(">"):
        label = lines[0][1:].strip()
        if not label:
            raise ValueError("The FASTA header needs a sequence name.")
        lines = lines[1:]
    if any(line.startswith(">") for line in lines):
        raise ValueError("Provide only one FASTA record.")

    sequence = "".join("".join(lines).split())
    if not sequence or len(sequence) > MAX_RESIDUES:
        raise ValueError("Provide a sequence of 1 to 30 residues.")
    if set(sequence) - AMINO_ACIDS:
        raise ValueError("Use the 20 canonical amino-acid letters.")
    return label, sequence.upper()


def write_geometry(label: str, sequence: str, conformation: str, terminal_oxt: bool, output_dir: Path) -> None:
    phi = psi = None
    if conformation == "extended":
        structure = PeptideBuilder.make_extended_structure(sequence)
    else:
        phi, psi = PRESET_ANGLES[conformation]
        connections = len(sequence) - 1
        structure = PeptideBuilder.make_structure(sequence, [phi] * connections, [psi] * connections)
    if terminal_oxt:
        PeptideBuilder.add_terminal_OXT(structure, C_OXT_length=OXT_LENGTH)

    output_dir.mkdir(parents=True, exist_ok=True)
    pdb = PDBIO()
    pdb.set_structure(structure)
    pdb.save(str(output_dir / "peptidebuilder_structure.pdb"))

    atom_count = sum(1 for _ in structure.get_atoms())
    columns = ("sequence_id", "length", "conformation", "phi_deg", "psi_deg", "terminal_oxt", "oxt_length_angstrom", "atom_count")
    values = (label, len(sequence), conformation, phi, psi, terminal_oxt, OXT_LENGTH if terminal_oxt else None, atom_count)
    with (output_dir / "peptidebuilder_summary.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(columns)
        writer.writerow(values)
