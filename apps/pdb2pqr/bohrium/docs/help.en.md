# PDB2PQR Electrostatics Preparation User Guide

## Structure input

Upload a PDB, ENT, CIF or mmCIF file, optionally gzip-compressed with the original extension followed by `.gz`. Alternatively, enter one four-character PDB identifier to obtain an mmCIF from RCSB PDB. Choose one input mode. The decompressed structure limit is 1 MiB. Each job processes one structure. Use a reasonably complete structure with standard atom and residue identifiers. If an mmCIF omits required title or entity fields, export the structure as PDB.

## Force field and protonation

- **Force field** defaults to PARSE for Poisson–Boltzmann calculations. AMBER and CHARMM are useful when comparing against simulations parametrized with those force fields. PEOEPB, SWANSON and TYL06 provide other electrostatics parameter sets.
- **PROPKA** is off by default. Enable it to estimate titratable residue protonation at one pH from 0 to 14. The default pH is 7.0.
- **Debumping** and **hydrogen-bond optimization** are enabled by default and can be changed independently.
- **Keep chain IDs, drop water, preserve the input header and separate output fields with spaces** are off by default. Enable each as needed for the downstream reader.

## Results

`result.pqr` contains the structure with partial charges and atomic radii. `pdb2pqr.log` records unparameterized atoms, structure warnings and processing details. Review the log before downstream calculations.

This interface covers built-in force fields, one pH and one structure. pH series, custom force fields, external ligand parameters and electrostatics solvers use separate workflows.
