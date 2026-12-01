# Using DSSP

## Inputs and settings

Upload a PDB, ENT, CIF, mmCIF or PDBx file, or enter a four-character RCSB PDB identifier such as 1CRN. Gzip uploads are accepted up to 50 MiB after decompression. Each task analyzes the first model and all its chains. An optional DIC, CIF or mmCIF dictionary can also be uploaded.

| Setting | Default and behavior |
| --- | --- |
| Minimum PPII stretch | Defaults to 3 and also accepts 2. Sets the shortest continuous PPII segment |
| Calculate accessibility | Off. Enable to calculate residue solvent accessibility in the detailed mmCIF output. Legacy DSSP always calculates it |
| Write loop annotations | Off. Enable to write unassigned stretches as OTHER in the standard secondary-structure categories |
| Suppress detailed DSSP categories | Off. Preserves standard secondary structure and exports available categories when details are suppressed |
| Include legacy DSSP file | On. Annotated mmCIF remains available when chain identifiers or numbering exceed the width of the legacy format |

## Results

- `annotated.cif` retains the input atomic coordinates and contains standard and optional DSSP-specific categories.
- CSV tables are extracted from the original DSSP categories. Inspect the available residue identifiers, assignments, hydrogen bonds and accessibility columns.
- `legacy.dssp` is an optional fixed-width file. `provenance.json` records inputs, dictionary checksum, settings and stripped PDB line numbers. Consult `run.log` for engine messages.

Common assignments include H for alpha helix, E for beta strand, T for turn, S for bend and P for PPII. Residues missing required backbone atoms may lack assignments.
