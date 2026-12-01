# Usage

## Supply DNA

Paste one raw sequence or one or more FASTA records, or upload a UTF-8 `.txt`, `.fasta`, `.fa`, `.fas`, or `.seq` file up to 50 MiB. Raw wrapped lines form a single record. A FASTA header starts with `>`, followed by a nonempty name. Lowercase bases, whitespace, and common invisible copy-and-paste characters are handled. Recognized lines numbered consecutively by base position are accepted.

Use `A C G T R Y S W K M B D H V N`. An empty sequence, `U`, a gap, or a character outside the DNA alphabet produces an input error. Trailing groups of one or two bases are omitted and counted in the log.

## Settings

| Setting | Options and default |
| --- | --- |
| Reading frame | `1` (default), `2`, `3`, or `all6`. Forward offsets are positions 1, 2, and 3. Reverse offsets are positions 1, 2, and 3 of the reverse complement. |
| Genetic code | Standard `1` (default), vertebrate mitochondrial `2`, yeast mitochondrial `3`, or bacterial and plastid `11`. |
| Stop codon handling | `asterisk` (default) displays definite stops as `*`. `x` displays them as `X`. `truncate` discards the first definite stop and the rest of that frame. |
| Start from ATG | Off by default. When enabled, begin from the first exact `ATG` in the frame. A frame without one is omitted. |
| Minimum amino-acid length | `0` (default), `10`, `50`, or `100`. Unresolved amino acids count. Definite stops are excluded even when displayed as `X`. |

## Read the results

For the illustrative input `ATGGGCTAA` with default settings, the three triplets yield `MG*`. Download `translated.fasta` for pasted input, or a FASTA file with the upload's basename. Raw input uses the header `sequence`. A six-frame run adds `Frame +1` through `Frame -3` to the header in the order +1, +2, +3, −1, −2, −3.

Download `run.log` for aggregate settings and counts, plus details for up to 100 record/frame combinations. The log includes omitted frames, trailing bases, and unresolved codons. It omits full sequences and record names. The job reports an error if every selected translation is empty or excluded by the filters.
