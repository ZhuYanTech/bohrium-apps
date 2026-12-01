import re
from collections import Counter
from pathlib import Path

from Bio.Seq import Seq

DNA_BASES = set("ACGTRYSWKMBDHVN")
MAX_FILE_BYTES = 50 * 1024**2
INVISIBLE_CHARACTERS = str.maketrans("", "", "\u00ad\u200b\u200c\u200d\u200e\u200f\u2060\ufeff")
NUMBERED_LINE = re.compile(r"(?:(\d+)\s+)?([A-Za-z.\-]+(?:\s+[A-Za-z.\-]+)*)(?:\s+(\d+))?")


def normalize_sequence(lines: list[str], record_number: int) -> str:
    matches = [NUMBERED_LINE.fullmatch(line) for line in lines]
    if matches and all(matches):
        parts = [match.groups() for match in matches]
        numbering_patterns = {(start is not None, end is not None) for start, _, end in parts}
        if len(numbering_patterns) == 1 and numbering_patterns != {(False, False)}:
            counts = 0
            cleaned = []
            for start, bases, end in parts:
                compact = "".join(bases.split())
                if start is not None and int(start) != counts + 1:
                    raise ValueError(f"Record {record_number}: inconsistent start position in sequence display.")
                counts += len(compact)
                if end is not None and int(end) != counts:
                    raise ValueError(f"Record {record_number}: inconsistent end position in sequence display.")
                cleaned.append(compact)
            lines = cleaned
    sequence = "".join("".join(lines).split())
    if not sequence:
        raise ValueError(f"Record {record_number}: sequence is empty.")
    invalid = sorted(set(sequence) - DNA_BASES - {base.lower() for base in DNA_BASES})
    if invalid:
        raise ValueError(f"Record {record_number}: invalid DNA character(s) {invalid!r}.")
    return sequence.upper()


def read_sequences(text: str, upload: Path | None) -> list[tuple[str, str]]:
    if upload and text.strip():
        raise ValueError("Provide either pasted DNA or one file.")
    if upload:
        if upload.stat().st_size > MAX_FILE_BYTES:
            raise ValueError("The uploaded file exceeds 50 MiB.")
        text = upload.read_text(encoding="utf-8-sig")
    lines = [line.strip() for line in text.translate(INVISIBLE_CHARACTERS).splitlines() if line.strip()]
    if not lines:
        raise ValueError("Provide at least one DNA sequence.")

    if not lines[0].startswith(">"):
        return [("sequence", normalize_sequence(lines, 1))]

    records = []
    header = None
    sequence_lines = []
    for line in lines:
        if line.startswith(">"):
            if header is not None:
                records.append((header, normalize_sequence(sequence_lines, len(records) + 1)))
            header = line[1:].strip()
            if not header:
                raise ValueError(f"Record {len(records) + 1}: FASTA header is empty.")
            sequence_lines = []
        else:
            sequence_lines.append(line)
    records.append((header, normalize_sequence(sequence_lines, len(records) + 1)))
    return records


def translate_file(
    text: str,
    upload: Path | None,
    reading_frame: str,
    genetic_code: int,
    stop_handling: str,
    start_at_atg: bool,
    minimum_length: int,
    output_dir: Path,
) -> None:
    records = read_sequences(text, upload)
    frames = (1, 2, 3, -1, -2, -3) if reading_frame == "all6" else (int(reading_frame),)
    results = []
    details = []
    totals = Counter()
    for record_number, (header, sequence) in enumerate(records, 1):
        reverse = str(Seq(sequence).reverse_complement()) if reading_frame == "all6" else ""
        for frame in frames:
            strand = sequence if frame > 0 else reverse
            fragment = strand[abs(frame) - 1:]
            status = "retained"
            if start_at_atg:
                start = next((i for i in range(0, len(fragment) - 2, 3) if fragment[i:i + 3] == "ATG"), None)
                if start is None:
                    status = "no_atg"
                    fragment = ""
                else:
                    fragment = fragment[start:]

            usable = len(fragment) - len(fragment) % 3
            tail = len(fragment) - usable
            protein = str(Seq(fragment[:usable]).translate(table=genetic_code)) if usable else ""
            if stop_handling == "truncate":
                protein = protein.split("*", 1)[0]
            amino_acids = len(protein) - protein.count("*")
            unresolved = protein.count("X")
            if status == "retained":
                if not protein:
                    status = "empty"
                elif amino_acids < minimum_length:
                    status = "below_minimum"
                else:
                    label = f"{header} Frame {frame:+d}" if reading_frame == "all6" else header
                    if stop_handling == "x":
                        protein = protein.replace("*", "X")
                    results.append((label, protein))
            totals[status] += 1
            totals["trailing_bases"] += tail
            totals["unresolved_codons"] += unresolved
            if len(details) < 100:
                details.append(
                    f"record {record_number}, frame {frame:+d}: {status}, "
                    f"amino_acids={amino_acids}, trailing_bases={tail}, unresolved_codons={unresolved}"
                )

    if not results:
        raise ValueError("No translation was retained. Review the reading frame, ATG setting, and minimum length.")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_name = f"{upload.stem}.fasta" if upload else "translated.fasta"
    with (output_dir / output_name).open("w", encoding="utf-8") as fasta:
        for header, protein in results:
            fasta.write(f">{header}\n")
            for index in range(0, len(protein), 80):
                fasta.write(f"{protein[index:index + 80]}\n")

    lines = [
        f"Input records: {len(records)}",
        f"Input bases: {sum(len(sequence) for _, sequence in records)}",
        f"Reading frame: {reading_frame}",
        f"Genetic code: {genetic_code}",
        f"Stop codon handling: {stop_handling}",
        f"Require ATG: {start_at_atg}",
        f"Minimum amino-acid length: {minimum_length}",
        f"Retained translations: {totals['retained']}",
        f"Frames omitted (no ATG): {totals['no_atg']}",
        f"Frames omitted (empty): {totals['empty']}",
        f"Frames omitted (below minimum): {totals['below_minimum']}",
        f"Untranslated trailing bases: {totals['trailing_bases']}",
        f"Unresolved codons (X before stop formatting): {totals['unresolved_codons']}",
        "",
        "Details for up to 100 record/frame combinations:",
        *details,
    ]
    (output_dir / "run.log").write_text("\n".join(lines) + "\n", encoding="utf-8")
