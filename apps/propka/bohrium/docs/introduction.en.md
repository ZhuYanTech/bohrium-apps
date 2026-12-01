# PROPKA 3 Protein pKa prediction

Predict pKa values for ionizable groups from a three-dimensional protein or protein–ligand structure. PROPKA 3.5.1 accounts for electrostatic, hydrogen-bonding, and desolvation effects in the structural environment and reports the shift from the model pKa. Use the results to interpret titratable sites in their local environments.

Each job takes one PDB, ENT, CIF, or mmCIF file or a four-character public RCSB PDB identifier. Results include a per-site table, the native report with folding and charge profiles, and a log. Options restrict chains or titratable residues, display an alternative state for coupled groups, and set the pH range for profiles.

Near a site's pKa, both protonation states can be appreciably populated. Use the predictions for estimation and comparison given the submitted coordinates and model. Target pH does not directly set a predicted site pKa.

Source: [jensengroup/propka](https://github.com/jensengroup/propka), pinned to 3.5.1, LGPL-2.1.
