# Solvent-accessible surface area guide

Solvent-accessible surface area (SASA) estimates the area that a solvent probe can reach. The app uses the Shrake–Rupley method with 92 test points per heavy atom.

## Inputs

Upload PDB, ENT, CIF, mmCIF, PDBx, or a ZIP of structures, or enter a four-character PDB ID. Use ZIP for batches.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Probe radius | 1.4 Å | Choose 1.4, 1.8, or 2.0 Å. Use the same radius when comparing structures. |

## Output files

`residues.csv` reports residue areas and exposure labels. `chains.csv` and `summary.csv` summarize chains and structures. Absolute areas are in Å².

## Examples

`1UBQ` has one chain and 76 residues. Total area is approximately 4888.35 Å² at 1.4 Å and 4837.27 Å² at 1.8 Å.

## Interpretation and limitations

Relative solvent accessibility (RSA) uses a 1.4 Å probe and residue reference areas. Below 20% is buried and above 50% is exposed. Termini and residues without a reference are annotated. Hydrogen and deuterium are excluded. Sampling, probe radius, and reference areas affect cross-tool comparisons.
