# Usage

## Supply a protein sequence

Choose one input method. Paste a protein sequence or multi-record FASTA, upload a `.txt`, `.fasta`, `.fa`, `.fas`, or `.pdb` file up to 1 MB, or enter a four-character RCSB PDB identifier. A PDB upload uses the protein residues observed in each chain of the first model. A PDB identifier fetches the entry's FASTA. For an entry that includes nucleic acids, paste only the protein FASTA records you want to analyze.

Use the 20 standard amino-acid codes. Each job accepts up to 100 sequence records.

## Read the results

| File | Contents |
| --- | --- |
| `summary.csv` | Sequence name and length, estimated pI, net charge at pH 7, and the plot's basename |
| `charge.csv` | The estimated charge at pH 0–14 in increments of 0.1 |
| `charge_001.png` and `charge_001.svg` | Static plots for the first sequence, with incrementing filenames for additional sequences |
| `run.json` | Biopython version and number of analyzed records |

The dashed vertical marker shows where positive and negative contributions balance. Net charge generally decreases as pH increases. The pI uses bisection until its pH interval is at most 0.01 wide.

The model uses sequence and pKa parameters. The charge of a folded or modified protein may also depend on local structure, post-translational modifications and ionic strength.
