# PDB2PQR Electrostatics Preparation

PDB2PQR prepares existing structures for continuum electrostatics calculations. PQR retains atomic coordinates and replaces the PDB occupancy and temperature factor columns with partial charges and radii. A downstream solver uses those parameters to represent the charge distribution and dielectric boundary.

The program rebuilds recognizable missing atoms, resolves steric clashes, optimizes the hydrogen-bond network and assigns force-field parameters. Optional PROPKA estimates titratable residue protonation at one specified pH. Results are a PQR file and a processing log.

[GitHub](https://github.com/Electrostatics/pdb2pqr)
