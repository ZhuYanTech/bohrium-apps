# Ramachandran plot guide

Plot the protein backbone φ and ψ dihedral angles. Residue-specific reference distributions classify favored, allowed, and outlier locations.

## Inputs

Upload PDB, ENT, CIF, mmCIF, or PDBx, or enter one four-character PDB ID. The first model is analyzed. A measurable residue must have a complete, connected backbone.

## Settings

Look up reference density on a 2° grid. Densities of at least 0.02 are favored. The allowed cutoff is 0.0005 for general residues, 0.002 for cis-proline, and 0.001 for each of the other four classes. Values below the class cutoff are outliers.

## Output files

`ramachandran.csv` contains chain, residue, reference class, φ, ψ, density, and classification. `ramachandran.png` plots observations and reference distributions.

## Examples

The `1UBQ` mmCIF example has 74 measurable residues with angles within −180° to 180°.

## Interpretation and limitations

Classification covers measurable residues. Termini, missing backbone atoms, and chain breaks can reduce coverage. Values near grid boundaries can differ from interpolation methods. Inspect outliers using the local structure or experimental density.
