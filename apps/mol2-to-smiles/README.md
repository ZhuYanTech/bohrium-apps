# MOL2 to SMILES

This Bohrium app exports canonical isomeric SMILES from one or more MOL2 records. RDKit 2025.9.6 performs conversion and sanitization. When the direct MOL2 reader fails, Open Babel 3.1.1 can translate the record to SDF for a second attempt.

The container entry point is `/app/launching.py`. Build from the full public Git commit provided in `APP_SOURCE_REF`. Published text and instructions are in [bohrium/docs](bohrium/docs).
