# User guide

Upload one file or paste its contents. The input limit is 50 MiB. The converter uses the input contents and filename extension to recognize the format. For CSV or TSV, use `sequence` and `name` columns, or headerless rows with name followed by sequence. Plain text is split into records at blank lines. The PDB reader uses SEQRES when available and falls back to the sequence represented by coordinates.

| Option | Default and effect |
| --- | --- |
| Sequence type | Auto-detect. Select DNA, RNA, nucleotide or protein to specify an alphabet. |
| Names | Keep input names. Numbered names use the prefix seq by default and can retain the original description. |
| Wrapping | 80 characters per line. Use 60, a single line or a custom width if needed. |
| Gaps and stops | Alignment gaps and stop markers are removed by default. The switches preserve gaps or a terminal stop marker. |
| Letter case | Uppercase by default. Lowercase and original case are available. |
| Validation | Lenient mode cleans and reports invalid characters. Strict mode stops on invalid characters. Off retains letters and applies the gap and terminal stop settings. |

Download `converted.fasta` and `run.log`. The log records the detected format, record counts, removed characters and reasons for skipped records. FASTQ quality values stay in the original file.
