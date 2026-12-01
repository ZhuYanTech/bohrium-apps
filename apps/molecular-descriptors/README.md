# Molecular Descriptors

This Bohrium app uses RDKit 2025.9.6 to calculate molecular features from SMILES. It provides physicochemical properties, drug-likeness properties and rule counts, the full RDKit descriptor catalog, and structural fingerprints. Results are written to a CSV with one row per input.

The container entry point is `/app/launching.py`. Build from the full public Git commit provided in `APP_SOURCE_REF`. Published text and instructions are in [bohrium/docs](bohrium/docs).
