# PDBFixer User Guide

## Input

Upload one PDB, ENT, CIF, mmCIF, PDBx, or gzip-compressed coordinate file, or enter an RCSB PDB ID such as 1UBQ. Choose one input method. The uncompressed limit is 50 MiB. Upload a single-model PDB. For mmCIF, PDBFixer reads the first model.

## Parameters

| Parameter | Default | Effect |
| --- | --- | --- |
| Heterogens | `all` | `all` retains all heterogens, `water` retains water, and `none` removes recognized heterogens. |
| Add missing residues | Off | Fill gaps supported by the structure's sequence records. Enable missing heavy atoms as well. |
| Add missing heavy atoms | On | Add recognizable missing heavy atoms using templates. |
| Add missing hydrogens | On | Add hydrogens at the selected pH. |
| pH for hydrogen placement | 7.0 | Accepted range 0–14. Applies when hydrogens are added. |
| Replace recognized nonstandard residues | Off | Convert recognized nonstandard residues using native templates. |
| Remove chains | Blank | Enter comma-separated chain IDs such as A,B. Leave blank to keep all chains. |
| Output format | `pdb` | Select `pdb` or `mmcif`. |

## Output and interpretation

Download `fixed.pdb` or `fixed.cif` from the output directory. Read `processing.json` for the chain IDs, heterogen setting, hydrogen placement pH, and changes in atom counts. A count change is the difference in total atoms before and after that step.

Added coordinates are inferred from templates. Inspect the local geometry and retained components before downstream analysis.
