# Chou-Fasman User Guide

## Input

Choose one input. Paste raw amino-acid sequence or FASTA text, upload a `.txt`, `.fasta`, `.fa`, or `.fas` file, or enter up to ten comma-separated four-character RCSB PDB identifiers. Sequence lines can wrap. FASTA headers separate records. Use the twenty standard amino-acid letters.

## Rules

The calculation starts helices from four helix formers in six residues and sheets from three sheet formers in five residues. Four-residue means determine extension. Overlaps follow the greater mean propensity. Qualifying turns receive T, and unassigned residues receive C.

## Output

| File | Description |
| --- | --- |
| `predictions.csv` | State string, H/E/T/C percentages, run counts, and mean run lengths per sequence |
| `residues.csv` | Residue propensities, classes, four-residue means, positional turn-frequency product, and assigned state |
| `run.json` | Sequence count and residue-table status |

Residue numbering starts at 1. The last three positions start no complete four-residue window, so its columns are empty. When the residue table exceeds 4 MiB, the summary and warning are retained. A propensity of 100 represents the background residue frequency. The turn column is a positional frequency product. Use observed structures to cross-check the sequence-based estimates.
