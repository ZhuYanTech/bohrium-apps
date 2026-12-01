# Multi-scale Hydrophobicity User Guide

## Input

Choose one source. Paste raw protein sequence or FASTA text, upload a `.txt`, `.fasta`, `.fa`, `.fas`, or `.pdb` file, or enter one four-character RCSB PDB identifier. Use FASTA headers to separate sequences. The first model of an uploaded PDB is processed one protein chain at a time.

## Settings

| Setting | Default | Behavior |
| --- | --- | --- |
| Sliding window | 9 | Use an odd number from 5 to 21. Positions start at 1 and mark the center of a complete window. Shorter records are skipped. |
| Scale | Eisenberg | Other options are Sweet, Fauchere, AbrahamLeo, Roseman, Janin, Rose, Miyazawa, BlackMould, Aboderin, Wilson, Cowan3.4, Cowan7.5, HoppWoods, Parker, BullBreese and Guy. |

Whitespace, digits on sequence lines, gaps and stop symbols are removed. B averages D and N, Z averages E and Q, and X averages the twenty standard amino acids. Windows containing U, O, or J average their scored residues.

## Output

- `profile_*.png` contains the charts. `profile.csv` contains the position, center residue, mean and count of scored residues.
- `summary.csv` lists the range, mean, baseline and score direction. `scale.csv` contains the scale values. `run.json` records skipped records and cleanup.
- The baseline is zero for scales spanning both signs and the mean of the twenty residues otherwise. Higher HoppWoods, Parker, BullBreese and Guy values indicate greater hydrophilicity. Keep the scale and window consistent when comparing sequences.
