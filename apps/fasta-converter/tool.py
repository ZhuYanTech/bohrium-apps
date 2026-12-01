import csv
import io
import re
from pathlib import Path

from Bio import AlignIO, SeqIO

MAX_INPUT_BYTES = 50 * 1024 * 1024
DNA = set("ACGTRYSWKMBDHVN")
RNA = set("ACGURYSWKMBDHVN")
PROTEIN = set("ACDEFGHIKLMNPQRSTUVWYBJXOZ")
ALPHABETS = {"dna": DNA, "rna": RNA, "nucleotide": DNA | RNA, "protein": PROTEIN}
FORMATS = {
    ".gb": "genbank", ".gbk": "genbank", ".gbff": "genbank", ".embl": "embl",
    ".fq": "fastq", ".fastq": "fastq", ".aln": "clustal", ".sto": "stockholm",
    ".phy": "phylip", ".phylip": "phylip", ".nex": "nexus", ".nexus": "nexus",
    ".msf": "msf", ".pdb": "pdb", ".ent": "pdb", ".cif": "cif", ".mmcif": "cif",
    ".csv": "table", ".tsv": "table",
}


def read_input(upload: Path | None, pasted: str) -> str:
    if bool(upload) == bool(pasted.strip()):
        raise ValueError("请选择一种输入方式：上传文件或粘贴正文。")
    if upload is not None:
        with upload.open("rb") as stream:
            data = stream.read(MAX_INPUT_BYTES + 1)
    else:
        data = pasted.encode("utf-8")
    if len(data) > MAX_INPUT_BYTES:
        raise ValueError("输入大小不能超过 50 MiB。")
    return data.decode("utf-8-sig")


def identify_format(content: str, suffix: str) -> str:
    head = content.lstrip()
    first = head.split("\n", 1)[0]
    if head.startswith(">"):
        return "fasta"
    if first.startswith("LOCUS "):
        return "genbank"
    if first.startswith("ID ") and "\nSQ " in content:
        return "embl"
    if first.startswith("@"):
        return "fastq"
    if first.upper().startswith(("CLUSTAL", "MUSCLE", "MAFFT")):
        return "clustal"
    if first.startswith("# STOCKHOLM"):
        return "stockholm"
    if first.upper().startswith("#NEXUS"):
        return "nexus"
    if first.startswith("data_"):
        return "cif"
    if "MSF:" in head[:2048] and "\n//" in head:
        return "msf"
    if re.fullmatch(r"\s*\d+\s+\d+\s*", first):
        return "phylip"
    if first.startswith(("HEADER ", "ATOM  ", "SEQRES", "MODEL ", "HETATM")):
        return "pdb"
    if suffix in FORMATS:
        return FORMATS[suffix]
    if "\t" in first or "," in first:
        return "table"
    return "text"


def table_records(content: str, suffix: str) -> list[tuple[str, str]]:
    delimiter = "\t" if suffix == ".tsv" or "\t" in content.split("\n", 1)[0] else ","
    rows = [row for row in csv.reader(io.StringIO(content), delimiter=delimiter) if any(x.strip() for x in row)]
    if not rows or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("CSV/TSV 须包含列数一致的记录。")
    headers = [value.strip().lower() for value in rows[0]]
    sequence_names = ("sequence", "seq", "dna", "rna", "protein")
    sequence_columns = [index for index, name in enumerate(headers) if name in sequence_names]
    if sequence_columns:
        column = sequence_columns[0]
        name_column = next((i for i, name in enumerate(headers) if name in ("id", "name", "title")), None)
        if name_column is None:
            name_column = next((i for i in range(len(headers)) if i != column), None)
        records = rows[1:]
    else:
        if len(rows[0]) != 2:
            raise ValueError("无表头的表格请使用两列：名称、序列。")
        column, name_column, records = 1, 0, rows
    return [(row[name_column].strip() if name_column is not None else "", row[column]) for row in records]


def records_from(content: str, kind: str, suffix: str) -> list[tuple[str, str]]:
    if kind == "table":
        return table_records(content, suffix)
    if kind == "text":
        return [("", entry) for entry in re.split(r"\n[ \t]*\n", content) if entry.strip()]
    if kind in ("clustal", "stockholm", "nexus", "msf", "phylip"):
        readers = ("phylip", "phylip-relaxed", "phylip-sequential") if kind == "phylip" else (kind,)
        for reader in readers:
            try:
                alignment = AlignIO.read(io.StringIO(content), reader)
                return [sequence_record(record) for record in alignment]
            except ValueError:
                if reader == readers[-1]:
                    raise
    if kind == "pdb":
        records = list(SeqIO.parse(io.StringIO(content), "pdb-seqres"))
        if not records:
            records = list(SeqIO.parse(io.StringIO(content), "pdb-atom"))
    else:
        records = list(SeqIO.parse(io.StringIO(content), "cif-atom" if kind == "cif" else kind))
    return [sequence_record(record) for record in records]


def sequence_record(record) -> tuple[str, str]:
    description = record.description
    header = description if description and description != "<unknown description>" else record.id
    return header, str(record.seq)


def detect_type(sequence: str) -> str:
    letters = {letter for letter in sequence.upper() if letter.isalpha() and letter.isascii()}
    if letters <= DNA:
        return "dna"
    if letters <= RNA:
        return "rna"
    if letters <= DNA | RNA:
        return "nucleotide"
    return "protein"


def clean_sequence(raw: str, options) -> tuple[str, str, int]:
    sequence = "".join(raw.split())
    kind = detect_type(sequence) if options.sequence_type == "auto" else options.sequence_type
    alphabet = ALPHABETS[kind]
    if options.validation != "off" and (
        (kind == "dna" and "U" in sequence.upper()) or (kind == "rna" and "T" in sequence.upper())
    ):
        raise ValueError("DNA 含 U 或 RNA 含 T，请核对序列类型。")
    cleaned = []
    for index, character in enumerate(sequence):
        if character in "-.":
            if options.preserve_gaps:
                cleaned.append(character)
        elif character == "*":
            if options.preserve_stops and index == len(sequence) - 1:
                cleaned.append(character)
        elif character.isascii() and (character.upper() in alphabet or (
            options.validation == "off" and character.isalpha()
        )):
            cleaned.append(character)
        elif options.validation == "strict":
            raise ValueError(f"第 {index + 1} 位出现不受支持字符：{character!r}")
    result = "".join(cleaned)
    if options.letter_case == "upper":
        result = result.upper()
    elif options.letter_case == "lower":
        result = result.lower()
    if not any(character.isalpha() for character in result):
        raise ValueError("未保留任何序列字符。")
    return result, kind, len(sequence) - len(result)


def convert(options, upload: Path | None, output: Path) -> None:
    content = read_input(upload, options.sequence_text)
    suffix = upload.suffix.lower() if upload else ""
    kind = identify_format(content, suffix)
    records = records_from(content, kind, suffix)
    prefix = options.prefix.strip()
    if options.names == "numbered" and not re.fullmatch(r"[A-Za-z0-9_.-]{1,60}", prefix):
        raise ValueError("编号前缀须为 1–60 个字母、数字、点、下划线或连字符。")
    width = options.custom_width if options.wrap == "custom" else int(options.wrap)
    output.mkdir(parents=True, exist_ok=True)
    report = [f"format: {kind}", f"input_records: {len(records)}", f"validation: {options.validation}"]
    with (output / "run.log").open("w", encoding="utf-8") as log:
        log.write("\n".join(report) + "\n")
        converted = []
        for index, (name, sequence) in enumerate(records, start=1):
            try:
                rendered, detected_type, removed = clean_sequence(sequence, options)
            except ValueError as exc:
                log.write(f"record {index}: skipped ({exc})\n")
                if options.validation == "strict":
                    raise ValueError(f"记录 {index}：{exc}") from exc
                continue
            description = " ".join(name.split())
            if options.names == "numbered":
                header = f"{prefix}_{len(converted) + 1}"
                if options.keep_descriptions and description:
                    header += f" {description}"
            else:
                header = description or f"seq_{index}"
            lines = [rendered[start:start + width] for start in range(0, len(rendered), width)] if width else [rendered]
            converted.append("\n".join([f">{header}", *lines]))
            log.write(f"record {index}: type={detected_type}, retained={len(rendered)}, removed={removed}\n")
        log.write(f"output_records: {len(converted)}\n")
    if not converted:
        raise ValueError("没有序列通过校验。请查看 run.log。")
    (output / "converted.fasta").write_text("\n".join(converted) + "\n", encoding="utf-8")
