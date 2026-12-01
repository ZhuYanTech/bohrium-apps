# FASTA File Splitter user guide

Upload one UTF-8 FASTA file (`.txt`, `.fasta`, `.fa`, `.fas`, `.fna` or `.faa`) or paste FASTA text. The input limit is 50 MB. This application processes the input in a Bohrium job.

Each record needs a nonempty header beginning with `>` and one or more lines of sequence. The splitter ignores blank lines, skips lines beginning with `#` or `;` with a warning, and removes whitespace from sequence lines. It preserves letter case and the markers `-`, `.`, `*` and `?`. Length totals count every retained sequence character. Wrapped sequence lines are joined into one output line per record. Invalid characters, empty headers and records without sequence produce a line-specific error.

## Split settings

| Mode | Default | Behavior |
| --- | --- | --- |
| By record count | Default mode, 1 record per file | Write up to the chosen number of records per file. Enter a whole number from 1 to 10,000. |
| Into a specified number of files | 2 files | Create contiguous groups of near-equal record counts, with larger groups first. Enter a whole number from 1 to 10,000. If there are fewer records, create one file per record and report the difference. |
| By total sequence length | 100,000 characters per file | Add complete records until the next would exceed the chosen limit. Enter a whole number from 1 to 10,000,000. An over-limit record gets its own file and a warning. |
| One file per record | No numeric setting | Write each record to its own file. |

Only adjacent records are grouped, and each sequence remains intact in every mode. Only the numeric setting for the selected mode affects grouping. A run can create up to 10,000 FASTA files.

## Naming and downloads

By default, the prefix is `fasta` and filenames are numbered as `fasta_part_001.fasta`. Sequential naming uses `fasta_1.fasta`, and header-based naming uses a filename-safe form of the first output header. Repeated basenames get numeric suffixes. Files retain the supported FASTA extension of the uploaded input. Pasted text and `.txt` uploads use `.fasta`.

Keep **Preserve original headers** enabled to retain FASTA titles. Turn it off to write globally numbered headers such as `Sequence_1`. Header-based filenames then use these generated titles. Repeated identifiers are reported when original headers are kept.

The optional `fasta_summary.txt` is enabled by default. It reports the record count, total sequence characters, generated files, per-file byte sizes and warnings. The prefix also applies to the summary. The always-written `run.log` records the settings and counts without disclosing header or sequence text.
