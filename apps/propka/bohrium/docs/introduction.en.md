# PROPKA 3 Protein pKa prediction

## What is PROPKA?

PROPKA is an empirical software program for structure-based pKa prediction in proteins and protein-ligand complexes. It starts from a model pKa for each recognized ionizable group, then estimates how desolvation, hydrogen bonding, nearby charges, and other features of the three-dimensional environment shift that value.

The method was introduced as a fast way to predict and rationalize protein pKa values from atomic coordinates. PROPKA 3 replaced the earlier split between buried and surface residues with a continuous treatment of desolvation and dielectric response. PROPKA 3.1 and later also support recognized ionizable groups in bound ligands and identify potentially coupled titratable groups.

### Core functionality

- **Protein pKa prediction**: Estimates pKa values for ASP, GLU, HIS, CYS, TYR, LYS, ARG, the N-terminus, and the C-terminus.
- **Environmental shift analysis**: Reports the total shift from each model pKa in the results table, while the native `.pka` report breaks that shift into its structural determinants.
- **Protein-ligand analysis**: Includes supported ionizable ligand groups when their chemistry can be recognized from the structure.
- **Coupled-site detection**: Flags interacting titratable groups for which alternative pKa assignments may need to be considered together.

### Why it is used

Ionization states affect protein charge, hydrogen-bond patterns, catalytic chemistry, ligand binding, and the preparation of structures for docking or molecular simulation. PROPKA provides site-specific estimates quickly enough to compare related structures, inspect unusually shifted residues, and guide protonation-state choices before more expensive calculations.

The result is a structure-based estimate, not a direct measurement or a constant-pH simulation. A different conformation, missing atoms, alternate side-chain placement, or changed ligand chemistry can produce a different prediction.

## Using the Bohrium app

The user guide preserves the reference tool's instructions and examples. In Bohrium, upload one structure or enter one four-character PDB ID per job. Submit multiple structures as individual jobs. Download the CSV, native `.pka` report, and log from the job outputs. The guide's Batch mode, searchable table, and pre-submit prompts describe the reference tool's interface.

Source: [jensengroup/propka](https://github.com/jensengroup/propka), pinned to 3.5.1, LGPL-2.1.
