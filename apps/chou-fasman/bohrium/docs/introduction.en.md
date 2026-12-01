# Chou-Fasman Secondary Structure

Use Chou–Fasman rules to assign helix (H), sheet (E), turn (T), or coil (C) to residues in an existing protein sequence. The calculation locates helix and sheet nuclei, extends and resolves overlapping regions, and scores four-residue turns. It illustrates how neighboring residues influence a sequence-based empirical assignment.

| Input | Output |
| --- | --- |
| Protein text, a FASTA file, or RCSB PDB identifiers | State string, state proportions, contiguous runs, and residue propensities |

This MIT-licensed implementation follows published Chou–Fasman rules and conformational parameters. [Open-source implementation](https://github.com/ZhuYanTech/bohrium-apps/tree/main/apps/chou-fasman)
