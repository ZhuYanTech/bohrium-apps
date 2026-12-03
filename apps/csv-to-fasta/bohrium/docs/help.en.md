# CSV to FASTA User Guide

## Inputs and settings

- Paste a table or upload CSV, TSV or TXT. The default is a header row, with column 1 as the label and column 2 as the sequence.
- Specify columns using one-based indices or exact header names. The delimiter can be detected or selected.
- Choose double quotes, single quotes or no quoting. Set output case, wrapping and label prefix. Sequence whitespace is removed by default.

## Results and interpretation

Download sequences.fasta. The summary records the delimiter and exported and skipped rows. Rows with absent columns, blank values or invalid characters are skipped.
