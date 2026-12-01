# Three-to-one amino acid converter guide

Convert three-letter amino acid codes into a one-letter sequence.

## Inputs

Paste one line of three-letter codes or upload TXT, FASTA, or SEQ. Use a file for multiple records. Extract plain text from Word or PDF before uploading.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Input delimiter | `auto` | Choose `hyphen`, `space`, `comma`, `tab`, `semicolon`, or `custom`. The default custom separator is `/`. |
| Unknown residues | `x` | Use X, `skip`, `error`, or preserve the original code in brackets with `bracket`. |
| Case, FASTA headers, and line wrapping | Uppercase, keep headers, 0 | Choose lowercase, disable header preservation, or set a line width. Use 0 for no wrapping. |

## Output files

Download `converted.txt`. Check `run.log` for the number of unknown codes.

## Examples

`Cys-Tyr-Ile-Gln-Asn-Cys-Pro-Leu-Gly` yields `CYIQNCPLG`. With custom `/` and `bracket`, `Ala/unknown/Arg` yields `A[unknown]R`.

## Interpretation and limitations

The conversion operates on amino acid codes. Check the unknown-code policy. Nucleotide translation and reconstruction of chemical modifications require separate workflows.
