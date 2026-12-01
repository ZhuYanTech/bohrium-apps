# Boltz-2 User Guide

## Inputs

| Input | Format and limits |
| --- | --- |
| Protein sequence | Required. Paste a single amino acid sequence or FASTA text. The maximum is 2,900 residues. |
| Ligand | Required. Enter a SMILES string or a Chemical Component Dictionary (CCD) code. When both are entered, the app uses SMILES. |
| Precomputed multiple sequence alignment (MSA) | Optional. Upload an `.a3m` whose first sequence matches the protein. An upload skips automatic alignment. |

## Prediction settings

| Setting | Default and behavior |
| --- | --- |
| Run without MSA | Off by default. ColabFold generates the alignment when no file is uploaded. Enable this setting for a single-sequence run and leave the alignment upload empty. |
| Output structure format | PDB by default. Select `mmcif` to get a CIF file. |
| Structure samples | Default 1, range 1–20. |
| Recycling iterations | Default 3, range 1–10. |
| Structure sampling steps | Default 200, range 50–500. |
| Generate input only | Off by default. Enable it to validate the inputs and write `input.yaml`. |
| Output directory | Defaults to `./output`. |

## Example and outputs

The repository example includes inputs for human KRAS G12C and sotorasib, an alignment file, and example result fields. Start with Generate Input Only to check that the protein and ligand are mapped to the intended chains.

| File | Purpose |
| --- | --- |
| `input.yaml` | Input passed to the model. |
| `predicted.pdb` or `predicted.cif` | Top-ranked predicted structure. |
| `confidence.json` | Global, local (pLDDT), and interface (ipTM) confidence scores. |
| `affinity.json` | Binding probability and predicted affinity when the affinity module runs successfully. |
| `report_zh.md` | Chinese interpretation report and notes on missing results. |
| `boltz_raw/` | Native Boltz outputs. |

Binding probability represents the model's estimate of whether the ligand binds. Predicted affinity is the base-10 logarithm of IC50 in μM. Consider structural confidence when interpreting the estimates and use experimental measurements to validate them. Ligands above the affinity module's heavy-atom limit receive structure outputs only.
