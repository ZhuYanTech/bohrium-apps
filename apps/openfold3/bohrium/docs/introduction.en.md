# OpenFold3 Structure Prediction

OpenFold3 uses a diffusion model to generate three-dimensional structures of biomolecular complexes and estimate confidence for each sample. This app runs OpenFold3 0.5.0 with OpenBind-0. A job contains one protein chain and can include one ligand, one DNA chain, and one RNA chain.

Outputs include ranked samples, the top-ranked structure in CIF or PDB format, and per-sample confidence scores. Inspect local confidence to identify regions that need review, and use global and interface scores to assess the predicted structure.

The upstream project is open source under Apache 2.0. [OpenFold3 GitHub](https://github.com/aqlaboratory/openfold-3)
