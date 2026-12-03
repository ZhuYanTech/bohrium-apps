# Open Reading Frame Finder User Guide

## Inputs and settings

- Supply one DNA sequence as text or a file. The default minimum is 75 nt with standard genetic code 1.
- Choose the forward, reverse or both strands. Start at ATG, a table-specific start or any non-stop codon.
- Range positions use one-based original coordinates. An end of zero means the end of the sequence. Nested ORFs in the same frame can be hidden.

## Results and interpretation

Download orfs.csv and translated.fasta. Start and end use original sequence coordinates and include the stop codon. The translated sequence omits the stop symbol. Ambiguous codons can translate to X.
