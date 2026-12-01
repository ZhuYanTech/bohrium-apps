# Protein Sequence Stability Metrics

Compare composition-based metrics for existing protein sequences. The instability index uses adjacent residue pairs. The aliphatic index, mean hydropathy and aromaticity summarize different aspects of composition. A separate charge estimate depends on the selected pH.

| Input | Output |
| --- | --- |
| One protein sequence or multiple FASTA records, with pH for the charge estimate | Full-precision CSV with one row per protein and metadata recording the calculation version |

[Open-source implementation dependency](https://github.com/biopython/biopython)
