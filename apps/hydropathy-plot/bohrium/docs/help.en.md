# Protein hydropathy plot guide

Calculate moving averages of consecutive residues on the Kyte–Doolittle scale. The result describes local hydropathy along the sequence.

## Inputs

Upload FASTA, TXT, PDB, or ENT, paste one protein sequence, or enter a four-character PDB ID. Use a file for multiple sequences.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Sliding window | 9 | Choose an odd integer from 5 to 21. All residues in the window contribute equally. |

## Output files

`hydropathy.csv` reports sequence ID, center position, center residue, and mean score. Each sequence also gets a `hydropathy_*.png` plot.

## Examples

Use `MKTAYIAKQR` and a window of 5. Positions 3–8 score approximately −0.44, 0.08, 1.22, 0.58, −0.48, and −1.12.

## Interpretation and limitations

Only complete windows are evaluated, so both ends are omitted. Larger windows smooth the curve. Positive scores generally indicate relative hydrophobicity. A 19-residue window can help inspect transmembrane propensity. The plot alone cannot establish a membrane-spanning structure.
