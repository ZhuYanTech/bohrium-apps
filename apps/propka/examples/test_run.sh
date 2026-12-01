#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT

python launching.py --structure examples/1UBQ.pdb --output_dir "$scratch/wrapped"
cp examples/1UBQ.pdb "$scratch"
(cd "$scratch" && propka3 --quiet 1UBQ.pdb)
cmp "$scratch/1UBQ.pka" "$scratch/wrapped/1UBQ.pka"
python - "$scratch/wrapped/propka-results.csv" <<'PY'
import csv
import sys
with open(sys.argv[1], newline="") as stream:
    rows = list(csv.DictReader(stream))
assert len(rows) > 10
assert all(row["Chain"] == "A" for row in rows)
assert all(abs(float(row["pKa"]) - float(row["Model pKa"]) - float(row["Shift"])) < 0.0001 for row in rows)
PY

python - "$scratch" <<'PYTHON'
from pathlib import Path
import sys
from Bio.PDB import MMCIFIO, PDBParser
model = PDBParser(QUIET=True).get_structure("1UBQ", "examples/1UBQ.pdb")
writer = MMCIFIO()
writer.set_structure(model)
writer.save(str(Path(sys.argv[1]) / "1UBQ.cif"))
PYTHON
python launching.py --structure "$scratch/1UBQ.cif" --output_dir "$scratch/cif"
cmp "$scratch/wrapped/propka-results.csv" "$scratch/cif/propka-results.csv"
grep -q 'mmCIF_conversion=True' "$scratch/cif/run.log"

cp examples/1UBQ.pdb "$scratch/1UBQ.ent"
python launching.py --structure "$scratch/1UBQ.ent" --chains 'A,Z' --titrate_only 'A:16 A:999' --output_dir "$scratch/subset"
grep -q 'Requested chains absent: Z' "$scratch/subset/run.log"
grep -q 'Requested residue absent' "$scratch/subset/run.log"
python launching.py --structure examples/1UBQ.pdb --enable-show_coupled --enable-keep_protons \
    --ph 6 --window_min 1 --window_max 12 --window_step 0.5 \
    --grid_min 1 --grid_max 12 --grid_step 0.2 --output_dir "$scratch/options"
test -s "$scratch/options/1UBQ_alt_state.pka"
grep -q 'window=(1.0, 12.0, 0.5) grid=(1.0, 12.0, 0.2)' "$scratch/options/run.log"

if python launching.py --structure examples/1UBQ.pdb --pdb_id 1UBQ --output_dir "$scratch/invalid"; then
    exit 1
fi
if python launching.py --structure examples/1UBQ.pdb --chains Z --output_dir "$scratch/invalid"; then
    exit 1
fi
if python launching.py --structure examples/1UBQ.pdb --grid_min 7 --grid_max 5 --output_dir "$scratch/invalid"; then
    exit 1
fi
