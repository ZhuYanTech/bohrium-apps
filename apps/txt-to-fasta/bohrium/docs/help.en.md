# Text to FASTA guide

Turn text containing sequences, numbering, or headers into FASTA. Each record starts with a `>` header followed by sequence lines.

## Inputs

Paste one line or upload TXT, FASTA, SEQ, CSV, or TSV. Use a file for multiple records or lines. Tables require `sequence` or `seq` and can include `name` or `id`. Extract plain text from Word or PDF first.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Record grouping | `auto` | Choose `blank` for blank-line grouping, `join` to combine, or `custom` with a separator. |
| Sequence type | `auto` | Set `dna`, `rna`, `nucleotide`, or `protein` if needed. |
| Names, wrapping, and case | `input`, 0, `upper` | Use `numbered` for generated IDs, set a width, or select `lower` or `original`. 0 disables wrapping. |
| Validation, gaps, and stops | `lenient`, both off | Choose `strict` or `off` validation. Enable gap or stop-symbol preservation when needed. |

## Output files

Download `sequences.fasta` and `run.log`. The log records skipped records and reasons.

## Examples

Input `1 mkt ayia` yields `MKTAYIA`. If headerless sequence lines split into separate records, use `join` and inspect the output.

## Interpretation and limitations

The extension is only part of the filename. Verify FASTA headers, record count, and log. Validation and grouping settings can change the output.
