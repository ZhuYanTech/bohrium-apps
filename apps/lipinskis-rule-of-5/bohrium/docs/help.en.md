# Lipinski rule of five guide

Check small-molecule properties using molecular weight, lipophilicity, hydrogen-bond donors, and hydrogen-bond acceptors.

## Inputs

Paste a single SMILES or upload SMI, SMILES, TXT, CSV, or TSV. Tables can include a `smiles` column and optional `name` or `id`. Use a file for batches.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Molecular weight | ≤ 500 Da | A value above the cutoff adds one violation. |
| LogP | ≤ 5 | Uses the LogP calculated by RDKit. |
| Hydrogen-bond donors | ≤ 5 | Counts donors from the molecular structure. |
| Hydrogen-bond acceptors | ≤ 10 | Counts acceptors from the molecular structure. |

## Output files

`lipinski.csv` retains names and SMILES and reports calculated properties, violation count, pass status, and parsing status. Invalid SMILES are marked on their own rows.

## Examples

Aspirin reports 180.16 Da, LogP 1.31, one donor, and three acceptors.

## Interpretation and limitations

Zero or one violation passes. Verify absorption and bioavailability separately. Structure representation and calculation method can affect cross-tool comparisons.
