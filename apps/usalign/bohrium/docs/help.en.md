# US-align Structure Alignment User Guide

## Inputs and settings

- Supply mobile and reference structures in PDB, ENT or mmCIF, optionally gzip-compressed. Each decompressed file is limited to 50 MiB.
- Choose monomer or complex mode. Protein or RNA atom rules can be forced, or detected automatically. Fast mode reduces search work.

## Results and interpretation

alignment.txt contains the native alignment and TM-scores normalized by each structure. transform.txt gives the rotation and translation of the mobile structure. This interface handles a pair of complete structures.
