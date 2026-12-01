# Molecular Dynamics Trajectory Analysis User Guide

## Files and controls

- **Topology or structure** accepts PDB, ENT, GRO, PSF, PRMTOP, PARM7 and TPR, up to 50 MiB. **Trajectory** accepts XTC, TRR, DCD, NC, NCDF, TRJ, MDCRD and XYZ, up to 500 MiB. The files need the same atom count and atom order.
- **Atom selection** uses MDAnalysis syntax. The default is `protein and name CA`. Refine the selection by residue, segment or atom name.
- **Reference** can be the first frame, last frame or average structure. The average uses sampled frames. With alignment enabled, sampled frames are fitted to the first frame before averaging.
- **Alignment** uses least-squares rigid fitting of at least three selected atoms and is enabled by default. **Frame step** defaults to 1. A step of 10 samples every tenth frame.
- **RMSD, RMSF and radius of gyration** are enabled by default and can be switched off individually. Radius of gyration requires usable masses for all selected atoms.

## Output and interpretation

`frames.csv` records original frame indices, time and selected time-series measurements. `rmsf.csv` is produced when RMSF is enabled and includes atom and residue identifiers. `summary.json` records settings and sampling counts. Length is in Å and time is in ps. Formats without time metadata use the reader's default time step.

Correct periodic jumps before analysis to avoid spurious changes when molecules cross the box boundary. Larger sampling steps may miss transient events. This release covers the three measurements above. Hydrogen bonds, clustering, principal components and solvent analysis use separate workflows.
