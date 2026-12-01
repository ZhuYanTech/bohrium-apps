# PLIP interaction profiling guide

PLIP detects non-covalent interactions in a supplied complex and reports the ligand, residues, and geometric details.

## Inputs

Upload one PDB or ENT protein–ligand complex or enter one four-character RCSB PDB ID. Retain the ligand HETATM records. Choose one input method. The upload form shows a 100 MB limit.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Model number | 1 | Select one model by number in a multi-model structure. |
| Select a ligand | All | Enter a ligand code such as `JQ1`. Leave blank for all recognized ligands. |
| Filter crystallization solvents | Off | Enable to exclude common crystallization additives such as DMS and EDO. |

## Output files

`interactions.csv` contains one interaction per row with ligand, chain, residue, and distance or angle. `report_zh.md` summarizes interaction types, ligands, and key residues. `plip_raw/` contains native reports for review.

## Examples

The public structure `1VSN` yields 13 interactions by default, including seven hydrogen bonds, four hydrophobic interactions, and two halogen bonds.

## Interpretation and limitations

The counts describe detected interaction patterns. Affinity requires a separate measurement or calculation. Model selection, coordinate quality, and crystallization additives can change the result.
