# Using IQ-TREE

## Inputs and settings

Upload an existing multiple sequence alignment or paste alignment text. Formats include FASTA, PHYLIP, NEXUS, CLUSTAL, MSF, and PoMo counts. Gzip uploads are accepted up to 50 MiB after decompression.

| Setting | Behavior |
| --- | --- |
| Sequence type | Auto-detected by default. Select nucleotide, protein, codon, binary, morphology, or translation to protein |
| Substitution model | Defaults to MFP for ModelFinder selection and tree inference. Native expressions such as TESTONLY, GTR+F+I+G4, and LG+G4 are also accepted |
| Ultrafast bootstrap replicates | Defaults to 0. Enter 1000–10000 when enabled |
| SH-aLRT replicates | Defaults to 0. Enter 1000–10000 when enabled |
| Random seed | Leaving it blank uses the program default. Specify 1–2147483647 to help reproduce a run |

## Results

- `tree.treefile` is the maximum-likelihood Newick tree. Branch lengths depend on the substitution model. When support estimates are enabled, use the native report to interpret the order and meaning of node labels.
- `tree.iqtree` includes the model, likelihood, and native summary. Ultrafast bootstrap may also produce a native consensus tree and splits data.
- `run.log` and `command.json` capture the run output and arguments. In model-selection-only modes, interpret the native model selection report.
