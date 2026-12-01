# Protein aliphatic index guide

The aliphatic index expresses the relative volume occupied by the side chains of alanine, valine, isoleucine, and leucine in a protein sequence.

## Inputs

Choose one input method. Paste one sequence in the single-line field. For multiple records, upload FASTA, TXT, or CSV with `id,sequence` or `name,seq` columns. You can also upload a PDB structure or enter a four-character PDB ID. PDB uploads use protein chains with coordinates in the first model and map supported modified residues such as MSE.

## Settings

The coefficients are fixed. With the molar percentages of the four residues as A, V, I, and L, the index is `A + 2.9V + 3.9(I + L)`. Case and whitespace are ignored. An empty sequence or an unsupported residue fails the batch.

## Output files

`results.csv` lists sequence ID, length, and index to two decimals. `aliphatic_index.csv` adds A, V, I, and L counts and reports the index to six decimals. Both files are sorted by ID.

## Examples

Paste `AV IL` to obtain ID `Sequence`, length 4, and index 292.50. PDB ID `1UBQ` yields 76 residues and an index of 100.00.

## Interpretation and limitations

An aliphatic index can exceed 100. It describes overall sequence composition. Use a stability measurement to assess actual thermal stability and a local profile to locate hydrophobic regions.
