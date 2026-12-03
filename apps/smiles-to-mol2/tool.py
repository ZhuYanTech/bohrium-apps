import csv
import io
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

MAX_INPUT_BYTES = 50*1024*1024
NAME_HEADERS = ("name", "id", "title", "compound")


@dataclass(frozen=True)
class Record:
    smiles: str
    name: str = ""
    reverse_if_invalid: bool = False


def read_text(pasted, source):
    if pasted.strip() and source:
        raise ValueError("Use either pasted text or one input file")
    if source:
        with source.open("rb") as stream:
            data = stream.read(MAX_INPUT_BYTES + 1)
    else:
        data = pasted.encode("utf-8")
    if len(data) > MAX_INPUT_BYTES:
        raise ValueError("Input exceeds the 50 MiB limit")
    return data.decode("utf-8-sig")


def parse_records(text, suffix):
    first_line = next((line for line in text.splitlines() if line.strip()), "")
    if not first_line:
        return []
    delimiter = None
    if suffix == ".tsv" or "\t" in first_line:
        delimiter = "\t"
    elif suffix == ".csv" or "," in first_line:
        delimiter = ","
    if delimiter is None:
        records = []
        for line in text.splitlines():
            if line.strip():
                name, sep, value = line.partition("\t")
                records.append(Record(value.strip(), name.strip(), True) if sep else Record(name.strip()))
        return records

    rows = [row for row in csv.reader(io.StringIO(text), delimiter=delimiter) if any(cell.strip() for cell in row)]
    if not rows:
        return []
    header = [cell.strip().casefold() for cell in rows[0]]
    if "smiles" in header:
        smiles_index = header.index("smiles")
        name_index = next((header.index(key) for key in NAME_HEADERS if key in header), None)
        records = []
        for row in rows[1:]:
            smiles = row[smiles_index].strip() if len(row) > smiles_index else ""
            name = row[name_index].strip() if name_index is not None and len(row) > name_index else ""
            records.append(Record(smiles, name))
        return records
    records = []
    for row in rows:
        if len(row) == 1:
            records.append(Record(row[0].strip()))
        elif len(row) == 2:
            records.append(Record(row[1].strip(), row[0].strip(), True))
        else:
            records.append(Record(""))
    return records



def report(output, rows):
    with (output/"conversion.csv").open("w",encoding="utf-8",newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("record","name","status","output","message"))
        writer.writerows(rows)
    if not any(row[2] == "converted" for row in rows):
        raise ValueError("No molecule could be converted. See conversion.csv.")

def run(options, output):
    path=Path(options.smiles_file.get_full_path()) if options.smiles_file else None
    input_lines=parse_records(read_text(options.smiles_text,path),path.suffix.lower() if path else "")
    if not 1<=len(input_lines)<=10:
        raise ValueError("Provide one to ten molecules.")
    output.mkdir(parents=True,exist_ok=True)
    rows=[]
    with TemporaryDirectory() as temp:
        folder=Path(temp)
        for index, record in enumerate(input_lines,1):
            source=folder/"input.smi"
            filename=f"molecule_{index:03d}.mol2"
            target=output/filename
            label=" ".join(record.name.split()) or f"molecule_{index}"
            values=(record.smiles,record.name) if record.reverse_if_invalid else (record.smiles,)
            detail="Invalid SMILES."
            for value in values:
                if not value or len(value)>4000 or any(c.isspace() for c in value):
                    continue
                source.write_text(f"{value}\t{label}\n",encoding="utf-8")
                command=["obabel","-ismi",str(source),"-omol2","-O",str(target),"--gen3d",
                         "medium" if options.optimize else "fastest"]
                command.append("-h" if options.add_hydrogens else "-d")
                try:
                    response=subprocess.run(command,capture_output=True,text=True,timeout=90)
                    detail=response.stderr.strip()[-280:]
                except subprocess.TimeoutExpired:
                    detail="Coordinate generation reached the time limit."
                    target.unlink(missing_ok=True)
                    continue
                if response.returncode==0 and target.is_file() and target.stat().st_size>0:
                    break
                target.unlink(missing_ok=True)
            if target.is_file():
                rows.append((index,label,"converted",filename,""))
            else:
                rows.append((index,label,"failed","",detail))
    report(output,rows)
