# Open Babel molecular conversion guide

Convert molecular records between formats. Options generate coordinates, handle hydrogen atoms, calculate partial charges, or minimize with a molecular force field.

## Inputs

Upload one file or paste one molecular string. Use a file for multiple molecules. Files are limited to 10 MiB. Auto-detection uses a recognized extension before inspecting content.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Input and output formats | `auto`, `mol` | Common codes are `smi`, `can`, `sdf`, `mol`, `mol2`, `pdb`, `pdbqt`, `xyz`, `cif`, `inchi`, and `cml`. Input additionally accepts `cdx` and output accepts `molreport`. Both support `fasta`. |
| Coordinates | `none` | Choose `2d` or `3d` when needed. |
| Hydrogen atoms and pH | `none`, blank pH | Hydrogen modes include `add`, `polar`, `nonpolar`, `delete`, and `delete_nonpolar`. Leave pH blank to disable correction. |
| Partial charges | `none` | Select `gasteiger` to enable. |
| Force field and steps | `none`, 250 | Choose `MMFF94`, `MMFF94s`, `UFF`, `GAFF`, or `Ghemical`. Minimization requires 3D coordinates and accepts 1–5000 steps. |

## Output files

Download `converted.<format>` and `run.log`. The log records conversion arguments, warnings, and record count.

## Examples

Paste ethanol SMILES `CCO` to get a MOL file with three heavy atoms. With a two-line SMILES file, output `sdf`, `2d`, and `add`, the output contains two records with explicit hydrogens.

## Interpretation and limitations

The output format may omit bond orders, coordinates, stereochemistry, or multiple records. Check the converted file and log. Conversions stop after 120 seconds.
