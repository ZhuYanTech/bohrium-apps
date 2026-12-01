# Usage

## Supply protein sequences

Paste one raw protein sequence or one or more FASTA records, or upload a UTF-8 `.txt`, `.fasta`, `.fa`, or `.fas` file. A plain sequence may span several lines and is named `Sequence_1`. Each FASTA record has a nonempty header after `>` and produces a row in input order. The sequence alphabet is the 20 standard amino acids in either case. Each sequence needs at least two residues.

Set the charge-estimate pH from 0 to 14. The default is 7.0. pH affects only the estimated net charge.

## Read the results

Download `stability.csv` for full-precision values and `run.json` for the Biopython version, sequence count and pH.

| Column | Meaning |
| --- | --- |
| `sequence_id` | FASTA header or the assigned name for plain text |
| `sequence_length` | Number of amino-acid residues |
| `instability_index` | Guruprasad index based on adjacent residue pairs |
| `instability_classification` | `Stable` below 40, otherwise `Unstable`, under the index's classification rule |
| `aliphatic_index` | Relative side-chain volume contribution by alanine, valine, isoleucine and leucine, calculated as 100 × (A + 2.9V + 3.9[I + L]) / sequence length |
| `gravy` | Mean Kyte–Doolittle hydropathy over the whole sequence |
| `aromaticity` | Fraction of phenylalanine, tryptophan and tyrosine residues |
| `estimated_net_charge` | Henderson–Hasselbalch charge estimate using Bjellqvist pKa values for termini and ionizable side chains |
| `charge_ph` | pH used for the charge calculation |
| `charged_residue_fraction` | Fraction of K, R, H, D and E residues |

These sequence descriptors summarize independent properties. Folding, melting temperature, shelf life and charge in a folded protein require structural or experimental evidence. Net charge can depend on the environment of ionizable groups. Whole-chain hydropathy averages over local variation.
