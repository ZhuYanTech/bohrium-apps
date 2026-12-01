# Use Clustal Omega

1. Choose a mode. Align sequences with a sequence set, align two profiles with profiles 1 and 2, or add sequences to a profile with a sequence set and profile 1.
2. Paste the contents or upload a file for each input. Existing profile columns are kept and gaps are inserted between columns as needed.
3. Choose the sequence type and output format, then submit. Select DNA or RNA explicitly for very short nucleotide sequences because automatic detection may classify them as protein.

Sequence and profile inputs accept FASTA (including A2M), Clustal, Phylip, MSF, Stockholm, SELEX, and Vienna. Gzip uploads are supported up to 50 MiB per input after decompression. Sequence input accepts standard FASTA or shorthand entries with one `>name SEQUENCE` per line. Begin comment lines with `#` and FASTA headers with `>`. Keep both at the start of their lines.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Output format | FASTA | Choose Clustal, Phylip, MSF, Stockholm, SELEX, or Vienna. Clustal includes a conservation line. |
| Refinement iterations | 0 | Set 0 to 5 iterations. Each iteration can rebuild the guide tree and refine the alignment. |
| Full distance matrix | Off | Compute all pairwise distances. Large inputs take more time and memory. |
| Output order | Input order | Choose tree order to group records by the guide tree. |
| Remove existing alignment | Off | Remove gaps in the sequences to be aligned. |
| Distance matrix or guide tree | Off | In sequence-only mode, each requires at least three sequences. Matrix or percent-identity output enables full matrix calculation. |

Advanced settings select the native input reader, force the main sequences to be treated as a profile, use pileup alignment or full matrices during refinement, apply distance correction, and show residue numbers. Kimura correction applies to aligned protein distances and cannot be combined with percent identity. Automatic settings may override explicit options. Cluster size, transitivity, guide-tree and HMM iteration limits, and output line width are adjustable. A negative HMM iteration cap suppresses the alignment file in sequence modes while allowing auxiliary files.

Upload a pairwise distance matrix or a Newick guide tree when one is available. A supplied guide tree cannot be used together with distance-matrix input or output. One HMMER profile HMM and one pseudocount settings file can be uploaded. Use separate alternating lines for each pseudocount name and value. The form accepts one profile HMM at a time and has no per-sequence HMM mapping field.

## Results

Download `alignment.*` for the alignment. Optional native files include `distance-matrix.txt`, `guide-tree.nwk`, `clustering.txt`, and `posterior.txt` when the selected mode produces them. The command, run messages, and any missing optional outputs are in `run.log`. Open the alignment in a multiple-sequence alignment viewer to inspect gaps and how the records line up.
