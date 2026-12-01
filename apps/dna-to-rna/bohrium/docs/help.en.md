# Usage

## Supply a sequence

Paste one raw DNA sequence or one or more FASTA records, or upload a UTF-8 `.txt`, `.fasta`, `.fa`, `.fas`, or `.seq` file up to 50 MB. Use the coding-strand sequence in its intended order. For a Word document or PDF, extract plain sequence text and paste it into the text field. FASTQ and recognized annotated formats require prior conversion to plain sequence or FASTA.

A raw sequence receives the header `Sequence`. For FASTA, put each header on a separate line starting with `>`. Spaces, blank lines and comments starting with `#` or `;` are removed from the sequence input. Common invisible document characters and typographic gaps are normalized in sequence lines. Matching start and end position numbers such as `1 ATGC 4` are removed.

## Settings

| Setting | Options and default |
| --- | --- |
| Output case | `upper` (default), `lower`, or `preserve`. The choice applies to sequence lines. |
| Line wrapping | `80` characters (default), `60`, or `none` for a single line per record. |
| Validate input | On by default. Accepts A, T, U, C, G, IUPAC ambiguity codes R, Y, S, W, N, K, M, B, D, H and V, and gaps `.` and `-`. Records with other characters are skipped and counted. Turn this off to retain the characters and log a warning. Existing U bases are retained and counted in a warning. |
| Add prefix to headers | On by default. Adds `rna_` directly after `>`. Turning it off retains the original names. |

## Read the results

For example, pasted `ATGC` with default settings yields a FASTA record named `rna_Sequence` with the sequence `AUGC`. Download `converted.fasta` for pasted input or a FASTA file with the upload's basename. The conversion preserves the strand direction and performs a change in notation.

Download `run.log` for converted and skipped record counts, the total number of retained characters and T replacements, settings, and normalization and warning details. Record names and sequences are omitted from the log. Empty records are skipped. The task reports an error if no valid records remain.
