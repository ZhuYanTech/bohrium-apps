# Use Molecular Descriptors

Molecular descriptors turn the molecular graph in a SMILES string into numeric features. Physicochemical properties describe molecular size, polarity, lipophilicity, hydrogen bonding, and rings. Fingerprints encode substructures as bitstrings.

## Input

Paste one SMILES string per line, such as `CCO` for ethanol. Use `name<TAB>SMILES` to label an entry. You can also upload one `.txt`, `.smi`, `.csv`, `.tsv`, or `.smiles` file. For CSV and TSV, use a `smiles` column and an optional `name`, `id`, `title`, or `compound` column. Without a header, a single column contains SMILES and two columns contain the name followed by SMILES.

Submit up to 5,000 entries per run. The input limit is 1 MiB, with up to 500 heavy atoms per molecule.

## Descriptor sets

| Preset | Output |
| --- | --- |
| All descriptors (default) | A summary of physicochemical properties and drug-likeness, followed by the full descriptor catalog, including EState, BCUT, surface-area, connectivity, shape, and fragment features. |
| Physicochemical | Formula, average and exact molecular weight, estimated octanol–water partition coefficient (LogP), topological polar surface area (TPSA), hydrogen-bond donors and acceptors, rotatable bonds, aromatic and total rings, fraction of sp³ carbons (Fsp3), molar refractivity (MR), formal charge, atom count, and bond count. |
| Drug-likeness | Physicochemical properties, quantitative estimate of drug-likeness (QED), synthetic accessibility score (SA Score), and counts of Lipinski, Veber, and Ghose rule violations. |
| Fingerprints | Radius-2, 2,048-bit Morgan (ECFP4) and 166-bit MACCS structural keys, exported as bitstrings and on-bit counts. |

## Results

Download `descriptors.csv` for one row per input with its name, SMILES, and selected fields. Floating-point values are rounded to four decimal places. Invalid or uncomputable entries retain their rows and show a reason in the `error` column. Individual unavailable catalog values are blank. See `run.log` for the selected preset and success and failure counts.

- Molecular weight is in g/mol and TPSA is in Å². Total atom count includes hydrogen, and bond count follows the input graph.
- QED ranges from 0 to 1. Lower SA Score values indicate lower estimated synthesis difficulty.
- Lipinski counts molecular weight above 500, LogP above 5, more than 5 hydrogen-bond donors, and more than 10 hydrogen-bond acceptors.
- Veber counts more than 10 rotatable bonds and TPSA above 140 Å².
- Ghose counts values outside 160 to 480 for molecular weight, −0.4 to 5.6 for LogP, 20 to 70 for total atom count including hydrogen, and 40 to 130 for molar refractivity.

These values are calculated from the submitted molecular graph for structural comparison and property checks. Conformation, solvation, and experimental conditions require separate assessment.
