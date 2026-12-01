# Multi-scale Protein Hydrophobicity Plot

Plot local hydrophobicity or hydrophilicity along existing protein sequences. Each point is the mean of the scored residues within a complete window. Choose from 17 scales, starting with the Eisenberg consensus scale, and export the charts and data for each sequence.

| Input | Output |
| --- | --- |
| Protein text, sequence file, PDB file, or RCSB PDB identifier | Profile plots, window-center data, summaries and selected scale |

Biopython provides the scale values and structure reader. Matplotlib renders the plots. [Biopython](https://github.com/biopython/biopython) · [Matplotlib](https://github.com/matplotlib/matplotlib)
