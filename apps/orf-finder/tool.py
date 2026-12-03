import csv
from pathlib import Path

from Bio.Data import CodonTable
from Bio.Seq import Seq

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

def read_sequences(text, plain=True):
    entries = []
    header = None
    chunks = []
    for value in text.splitlines():
        line = value.strip()
        if not line or line.startswith(("#", ";")):
            continue
        if line.startswith(">"):
            if header is None and chunks:
                raise ValueError("Place the FASTA header before the sequence.")
            if header is not None:
                entries.append((header, "".join(chunks)))
            header = line[1:].strip()
            chunks = []
        else:
            chunks.append("".join(line.split()))
    if header is not None:
        entries.append((header, "".join(chunks)))
    elif chunks and plain:
        entries.append(("Sequence", "".join(chunks)))
    if not entries or any(not name or not sequence for name, sequence in entries):
        raise ValueError("Use nonempty FASTA identifiers and sequences.")
    return entries

def run(options, output):
    entries = read_sequences(read_input(options))
    if len(entries)!=1:
        raise ValueError("Submit one DNA sequence.")
    label, seq = entries[0]
    seq = seq.upper()
    if len(seq)>10_000_000 or set(seq)-set("ACGTRYSWKMBDHVN"):
        raise ValueError("Use DNA IUPAC letters only, up to 10 million symbols.")
    if options.table not in CodonTable.unambiguous_dna_by_id:
        raise ValueError("Unsupported NCBI genetic code identifier.")
    table = CodonTable.unambiguous_dna_by_id[options.table]
    end = options.last or len(seq)
    if not options.first <= end <= len(seq):
        raise ValueError("Selected genomic range is outside the sequence.")
    selected = Seq(seq[options.first-1:end])
    strands = {"+":selected,"-":selected.reverse_complement()}
    if options.strand!="both":
        symbol = "+" if options.strand == "forward" else "-"
        strands = {symbol: strands[symbol]}
    starts = set(table.start_codons) if options.start_mode=="table" else {"ATG"}
    stops = set(table.stop_codons)
    output.mkdir(parents=True, exist_ok=True)
    count = 0
    with (output/"orfs.csv").open("w",encoding="utf-8",newline="") as stream, \
         (output/"translated.fasta").open("w",encoding="utf-8") as fasta:
        writer=csv.writer(stream)
        writer.writerow(["id","sequence","start","end","strand","frame","length_nt","start_codon","stop_codon"])
        for direction, content in strands.items():
            letters = str(content)
            for frame in range(3):
                active = []
                for index in range(frame,len(letters)-2,3):
                    codon = letters[index:index+3]
                    if codon in stops:
                        for start in active:
                            length = index+3-start
                            if length < options.minimum_nt:
                                continue
                            count += 1
                            ref=f"orf_{count}"
                            left,right=(options.first+start, options.first+index+2) if direction=="+" else (end-index-2,end-start)
                            initial=letters[start:start+3]
                            peptide=str(content[start:index].translate(table=options.table))
                            if options.start_mode=="table" and peptide:
                                peptide="M"+peptide[1:]
                            writer.writerow([ref,label,left,right,direction,frame+1,length,initial,codon])
                            fasta.write(f">{ref} {label} {direction}{frame+1} {left}-{right}\n{peptide}\n")
                            if options.skip_nested or options.start_mode=="any":
                                break
                            if count>100_000:
                                raise ValueError("Too many ORFs to export; restrict the analysis interval.")
                        active.clear()
                    elif options.start_mode=="any" or codon in starts:
                        if not active or (options.start_mode!="any" and not options.skip_nested):
                            active.append(index)
