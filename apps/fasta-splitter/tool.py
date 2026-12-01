import re
from collections import Counter
from dataclasses import dataclass
from io import StringIO
from pathlib import Path
from typing import Iterable, Iterator


MAX_BYTES = 50_000_000
MAX_FILES = 10_000
FASTA_EXTENSIONS = {".fa", ".fasta", ".fas", ".fna", ".faa"}
SEQUENCE = re.compile(r"[A-Za-z.*?\-]+")


@dataclass(frozen=True)
class Record:
    header: str
    sequence: str


def read_records(lines: Iterable[str]) -> tuple[list[Record], int, int]:
    records = []
    header = ""
    header_line = 0
    sequence_lines = []
    comments = 0
    whitespace = 0
    for line_number, line in enumerate(lines, 1):
        if line_number == 1:
            line = line.removeprefix("\ufeff")
        content = line.rstrip("\r\n")
        stripped = content.strip()
        if not stripped:
            continue
        if stripped.startswith(("#", ";")):
            comments += 1
            continue
        if stripped.startswith(">"):
            if header:
                if not sequence_lines:
                    raise ValueError(f"Header on line {header_line} has no sequence.")
                records.append(Record(header, "".join(sequence_lines)))
            header = stripped[1:].strip()
            header_line = line_number
            sequence_lines = []
            if not header:
                raise ValueError(f"Empty FASTA header on line {line_number}. Enter an identifier after >.")
            if any(ord(character) < 32 and character != "\t" for character in header):
                raise ValueError(f"Unsupported control character in the FASTA header on line {line_number}.")
            continue
        if not header:
            raise ValueError(f"Sequence on line {line_number} has no FASTA header. Begin with > and an identifier.")
        sequence = "".join(content.split())
        if not SEQUENCE.fullmatch(sequence):
            raise ValueError(f"Invalid sequence characters on line {line_number}. Use letters or the markers -, ., * and ?.")
        whitespace += len(content) - len(sequence)
        sequence_lines.append(sequence)

    if not header:
        raise ValueError("No FASTA records were found.")
    if not sequence_lines:
        raise ValueError(f"Header on line {header_line} has no sequence.")
    records.append(Record(header, "".join(sequence_lines)))
    return records, comments, whitespace


def split_groups(records: list[Record], options) -> Iterator[tuple[int, int]]:
    if options.split_mode == "parts":
        parts = min(options.number_of_files, len(records))
        size, extra = divmod(len(records), parts)
        start = 0
        for index in range(parts):
            end = start + size + (index < extra)
            yield start, end
            start = end
    elif options.split_mode == "length":
        start = 0
        length = 0
        for index, record in enumerate(records):
            record_length = len(record.sequence)
            if index > start and length + record_length > options.max_length:
                yield start, index
                start = index
                length = 0
            length += record_length
        yield start, len(records)
    else:
        size = 1 if options.split_mode == "individual" else options.records_per_file
        for start in range(0, len(records), size):
            yield start, min(start + size, len(records))


def safe_filename(value: str, fallback: str) -> str:
    allowed = re.sub(r"[^A-Za-z0-9._-]+", "_", value.strip()).strip("._-")
    return allowed[:80].rstrip(" .") or fallback


def split_fasta(options, source: Path | None, output: Path) -> None:
    if bool(source) == bool(options.fasta_text.strip()):
        raise ValueError("Upload a FASTA file or paste FASTA text.")
    if source:
        if source.stat().st_size > MAX_BYTES:
            raise ValueError("The input exceeds 50 MB.")
        with source.open(encoding="utf-8-sig") as fasta:
            records, comments, whitespace = read_records(fasta)
        extension = source.suffix.lower()
        if extension not in FASTA_EXTENSIONS:
            extension = ".fasta"
    else:
        if len(options.fasta_text.encode("utf-8")) > MAX_BYTES:
            raise ValueError("The input exceeds 50 MB.")
        records, comments, whitespace = read_records(StringIO(options.fasta_text, newline=None))
        extension = ".fasta"

    groups = []
    for group in split_groups(records, options):
        groups.append(group)
        if len(groups) > MAX_FILES:
            raise ValueError(f"These settings would create more than {MAX_FILES:,} FASTA files. Choose a larger group size.")

    duplicates = 0
    if options.preserve_headers:
        identifiers = Counter(record.header.split(maxsplit=1)[0] for record in records)
        duplicates = sum(count - 1 for count in identifiers.values())
    oversized = 0
    if options.split_mode == "length":
        oversized = sum(len(record.sequence) > options.max_length for record in records)
    warnings = []
    if comments:
        warnings.append(f"Ignored {comments} comment lines.")
    if duplicates:
        warnings.append(f"Preserved {duplicates} repeated sequence identifiers.")
    if options.split_mode == "parts" and options.number_of_files > len(records):
        warnings.append(f"Created {len(records)} non-empty files for {options.number_of_files} requested parts.")
    if oversized:
        warnings.append(f"Kept {oversized} complete records above the per-file length target.")

    output.mkdir(parents=True, exist_ok=True)
    prefix = safe_filename(options.prefix, "fasta")
    report_rows = []
    used_names = set()
    next_suffix = {}
    for number, (start, end) in enumerate(groups, 1):
        if options.naming == "header":
            first_header = records[start].header if options.preserve_headers else f"Sequence_{start + 1}"
            base = f"{prefix}_{safe_filename(first_header, f'sequence_{start + 1}')}"
        elif options.naming == "sequential":
            base = f"{prefix}_{number}"
        else:
            base = f"{prefix}_part_{number:03d}"
        stem = base
        suffix = next_suffix.get(base.casefold(), 2)
        while stem.casefold() in used_names:
            stem = f"{base}_{suffix}"
            suffix += 1
        next_suffix[base.casefold()] = suffix
        used_names.add(stem.casefold())

        filename = f"{stem}{extension}"
        path = output / filename
        total_length = 0
        with path.open("w", encoding="utf-8", newline="\n") as fasta:
            for index in range(start, end):
                record = records[index]
                header = record.header if options.preserve_headers else f"Sequence_{index + 1}"
                fasta.write(f">{header}\n{record.sequence}\n")
                total_length += len(record.sequence)
        report_rows.append(f"{filename}\t{end - start}\t{total_length}\t{path.stat().st_size}")

    totals = [
        f"Split mode: {options.split_mode}",
        f"FASTA records: {len(records)}",
        f"Sequence characters: {sum(len(record.sequence) for record in records)}",
        f"FASTA files created: {len(groups)}",
    ]
    settings = [
        f"Records per file: {options.records_per_file}",
        f"Requested parts: {options.number_of_files}",
        f"Maximum characters per file: {options.max_length}",
        f"Naming: {options.naming}",
        f"Preserve original headers: {options.preserve_headers}",
        f"Whitespace characters removed: {whitespace}",
        f"Comment lines ignored: {comments}",
        f"Repeated identifiers: {duplicates}",
        f"Oversized records: {oversized}",
    ]
    warning_lines = [f"Warning: {warning}" for warning in warnings]
    (output / "run.log").write_text("\n".join(totals + settings + warning_lines) + "\n", encoding="utf-8")
    if options.include_summary:
        summary = totals + ["", "File\tRecords\tSequence characters\tBytes"] + report_rows
        (output / f"{prefix}_summary.txt").write_text(
            "\n".join(summary + [""] + warning_lines) + "\n", encoding="utf-8",
        )
