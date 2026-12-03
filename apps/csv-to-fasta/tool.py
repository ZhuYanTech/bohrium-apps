import csv
import io
import json
import re
import textwrap
from pathlib import Path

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

DELIMITERS = {"comma": ",", "semicolon": ";", "tab": "\t", "pipe": "|"}
QUOTES = {"double": '"', "single": "'"}


def column_number(value, header):
    value = value.strip()
    if value.isdecimal() and int(value) > 0:
        return int(value) - 1
    if header.count(value) == 1:
        return header.index(value)
    raise ValueError(f"Column does not identify a unique heading or positive index: {value}")


def run(options, output):
    data = read_input(options, "table_file")
    separator = DELIMITERS.get(options.delimiter)
    if separator is None:
        try:
            separator = csv.Sniffer().sniff(data[:8192], delimiters=",;\t|").delimiter
        except csv.Error as error:
            raise ValueError("Set a delimiter for this table.") from error
    if "\n" in options.prefix or "\r" in options.prefix:
        raise ValueError("Keep the label prefix on one line.")
    reader = csv.reader(
        io.StringIO(data), delimiter=separator, quotechar=QUOTES.get(options.quote),
        quoting=csv.QUOTE_NONE if options.quote=="none" else csv.QUOTE_MINIMAL,
    )
    head = [item.strip() for item in next(reader, [])] if options.header else []
    title_index = column_number(options.id_column, head)
    seq_index = column_number(options.sequence_column, head)
    if title_index == seq_index:
        raise ValueError("Use different identifier and sequence columns.")
    if head and max(title_index, seq_index) >= len(head):
        raise ValueError("An index is outside the table headers.")
    output.mkdir(parents=True, exist_ok=True)
    exported = skipped = 0
    output_path = output/"sequences.fasta"
    with output_path.open("w",encoding="utf-8") as stream:
        for row in reader:
            if len(row) <= max(title_index, seq_index):
                skipped += 1
                continue
            title = " ".join(row[title_index].split())
            seq = row[seq_index].strip()
            if options.remove_spaces:
                seq = "".join(seq.split())
            if not title or re.fullmatch(r"[A-Za-z.*-]+",seq) is None:
                skipped += 1
                continue
            if options.output_case == "upper":
                seq = seq.upper()
            elif options.output_case == "lower":
                seq = seq.lower()
            if options.wrap != "none":
                seq = textwrap.fill(seq, int(options.wrap), break_on_hyphens=False)
            stream.write(f">{options.prefix}{title}\n{seq}\n")
            exported += 1
    (output/"summary.json").write_text(json.dumps({"records":exported,"skipped":skipped,"delimiter":separator}),encoding="utf-8")
    if not exported:
        raise ValueError("The table contains no exportable sequences.")
