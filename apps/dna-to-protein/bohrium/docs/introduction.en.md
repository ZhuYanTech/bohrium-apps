# DNA to Protein Translation

Translate an existing DNA sequence into its amino-acid representation. A reading frame determines where triplets start, and a genetic code maps each triplet to an amino acid or a stop. Ambiguous bases can yield a definite amino acid when the possible codons agree, or `X` when they do not.

| Input | Output |
| --- | --- |
| DNA text or single- or multi-record DNA FASTA | Protein FASTA and a run log with translation and warning counts |

[Open-source implementation dependency](https://github.com/biopython/biopython)
