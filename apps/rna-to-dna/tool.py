import re
from pathlib import Path
from string import ascii_lowercase, ascii_uppercase

ALLOWED = set("ATUCGRYSWNKMBDHV.-")
ALLOWED |= {base.lower() for base in ALLOWED}
MAX_UPLOAD_BYTES = 50_000_000
TO_DNA = str.maketrans("Uu", "Tt")
CASES = {
    "upper": str.maketrans(ascii_lowercase, ascii_uppercase),
    "lower": str.maketrans(ascii_uppercase, ascii_lowercase),
    "preserve": {},
}
DOCUMENT_CHARACTERS = {
    **dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u200e\u200f\u2060\ufeff")),
    **dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2013\u2014\u2212"), "-"),
}
NUMBERED_LINE = re.compile(r"(\d+)\s+([A-Za-z.\-\s]+?)\s+(\d+)")
OTHER_FORMAT = re.compile(r"^(?:LOCUS\s|CLUSTAL\s|#\s*STOCKHOLM\s|#NEXUS\b|MSF:)", re.IGNORECASE)


def read_records(text: str, upload: Path | None) -> tuple[list[tuple[str, list[str]]], int]:
    if upload and text.strip():
        raise ValueError("Provide either pasted RNA or one sequence file.")
    if upload:
        if upload.stat().st_size > MAX_UPLOAD_BYTES:
            raise ValueError("The uploaded file exceeds 50 MB.")
        text = upload.read_text(encoding="utf-8-sig")

    text = text.removeprefix("\ufeff")
    if any(ord(character) < 32 and character not in "\n\t\r\v\f" for character in text):
        raise ValueError("The input contains unreadable control characters.")
    lines = [line.lstrip() for line in text.splitlines() if line.strip()]
    if lines and OTHER_FORMAT.match(lines[0]):
        raise ValueError("Use plain sequence or FASTA input instead of FASTQ or an annotated file.")
    data_lines = [line for line in lines if not line.startswith(("#", ";"))]
    comments = len(lines) - len(data_lines)
    if not data_lines:
        raise ValueError("Provide at least one sequence.")
    fastq = data_lines[0].startswith("@") and any(line.startswith("+") for line in data_lines[1:])
    if fastq or OTHER_FORMAT.match(data_lines[0]):
        raise ValueError("Use plain sequence or FASTA input instead of FASTQ or an annotated file.")

    if not data_lines[0].startswith(">"):
        if any(line.startswith(">") for line in data_lines[1:]):
            raise ValueError("Place the first FASTA header before any sequence lines.")
        return [("Sequence", data_lines)], comments

    records = []
    header = None
    sequence_lines = []
    for line in data_lines:
        if line.startswith(">"):
            if header is not None:
                records.append((header, sequence_lines))
            header = line[1:]
            sequence_lines = []
        else:
            sequence_lines.append(line)
    records.append((header, sequence_lines))
    return records, comments


def clean_lines(lines: list[str]) -> tuple[str, int, int]:
    chunks = []
    characters_so_far = 0
    numbered_lines = 0
    document_lines = 0
    for line in lines:
        clean = line.translate(DOCUMENT_CHARACTERS)
        document_lines += clean != line
        match = NUMBERED_LINE.fullmatch(clean.strip())
        compact = "".join(clean.split())
        if match:
            start, residues, end = match.groups()
            bases = "".join(residues.split())
            if int(start) == characters_so_far + 1 and int(end) == characters_so_far + len(bases):
                compact = bases
                numbered_lines += 1
        chunks.append(compact)
        characters_so_far += len(compact)
    return "".join(chunks), numbered_lines, document_lines


def convert_file(
    text: str,
    upload: Path | None,
    output_case: str,
    wrap: str,
    validate_input: bool,
    add_header_prefix: bool,
    output_dir: Path,
) -> None:
    records, comments = read_records(text, upload)
    converted = []
    warnings = []
    total_characters = 0
    total_replacements = 0
    numbered_lines = 0
    document_lines = 0
    for index, (header, lines) in enumerate(records, 1):
        sequence, numbered, document = clean_lines(lines)
        numbered_lines += numbered
        document_lines += document
        if not header.strip() or not sequence:
            warnings.append(f"Record {index}: skipped an empty header or sequence.")
            continue

        invalid = sum(character not in ALLOWED for character in sequence)
        if invalid and validate_input:
            warnings.append(f"Record {index}: skipped {invalid} nonstandard symbol occurrence(s).")
            continue
        if invalid:
            warnings.append(f"Record {index}: retained {invalid} nonstandard symbol occurrence(s).")
        thymine = sequence.count("T") + sequence.count("t")
        if thymine:
            warnings.append(f"Record {index}: retained {thymine} existing DNA base(s) T or t.")

        name = f"dna_{header}" if add_header_prefix else header
        output = sequence.translate(TO_DNA).translate(CASES[output_case])
        converted.append((name, output))
        total_characters += len(output)
        total_replacements += sequence.count("U") + sequence.count("u")

    if not converted:
        raise ValueError(f"No valid sequence records remain after checking {len(records)} input record(s).")
    output_dir.mkdir(parents=True, exist_ok=True)
    fasta_name = f"{upload.stem}.fasta" if upload else "converted.fasta"
    with (output_dir / fasta_name).open("w", encoding="utf-8") as handle:
        for header, sequence in converted:
            handle.write(f">{header}\n")
            width = len(sequence) if wrap == "none" else int(wrap)
            for start in range(0, len(sequence), width):
                handle.write(f"{sequence[start:start + width]}\n")

    log = [
        f"Output case: {output_case}",
        f"Line wrapping: {wrap}",
        f"Validate input: {validate_input}",
        f"Add rna_ header prefix: {add_header_prefix}",
        f"Input records: {len(records)}",
        f"Converted records: {len(converted)}",
        f"Skipped records: {len(records) - len(converted)}",
        f"Converted sequence characters: {total_characters}",
        f"U or u replacements: {total_replacements}",
        f"Comment lines removed: {comments}",
        f"Numbered lines cleaned: {numbered_lines}",
        f"Lines with document characters normalized: {document_lines}",
        f"Warnings: {len(warnings)}",
        *warnings,
    ]
    (output_dir / "run.log").write_text("\n".join(log) + "\n", encoding="utf-8")
