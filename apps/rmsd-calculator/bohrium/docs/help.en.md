# Protein structure RMSD guide

Root-mean-square deviation (RMSD) measures positional differences between matched atoms. Rigid fitting can remove global rotation and translation first.

## Inputs

Provide a reference and a comparison as PDB, ENT, CIF, mmCIF, or PDBx files, or use PDB IDs. Upload a ZIP on the comparison side for multiple structures.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Measurement and fit atoms | `ca`, `same` | Measurement accepts `ca`, `backbone`, `protein`, `heavy`, or `all`. Fit on the same or a separate selection. |
| Comparison mode and chain mapping | `structure` | Choose `chain` or use `mapped` with a mapping such as `A:X,B:Y`. |
| Models and weighting | `first`, `uniform` | `all` evaluates all model pairs. Choose `mass` for mass weighting. |
| Fit and measurement residue ranges | Unrestricted | Specify ranges such as `1:76,80` independently. |
| Automatic fitting and fitted structures | Both on | Automatic fitting uses Kabsch. Disable fitting to compare original coordinates. |

## Output files

`rmsd.csv` reports global deviation, coverage, and match counts. `per_residue.csv` contains residue-level results. `rmsd_transformations.json` records rotations and translations. Fitted structures are optional.

## Examples

A `1UBQ` self-comparison should be near 0 Å. With defaults against the first `1D3Z` model, the comparison matches 76 Cα atoms and yields about 0.5214 Å.

## Interpretation and limitations

Atoms match by chain, residue, and atom identifier. Interpret RMSD together with coverage. A low value on few atoms cannot establish whole-structure agreement. Fitting requires at least three noncollinear matched atoms.
