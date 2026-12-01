# DSSP 蛋白质二级结构注释

[中文介绍](bohrium/docs/introduction.zh.md) · [使用手册](bohrium/docs/help.zh.md) · [English guide](bohrium/docs/help.en.md)

## Local image packaging

The local Dockerfile uses the Linux amd64 Launching SDK base and the pinned conda-forge DSSP package. Install DSSP 4.5.8 (`py311h2df2771_1`) in a temporary prefix. Export `mkdssp`, linked libraries, dictionaries and license notices. Split the original `components.cif.gz` into five numbered parts and preserve their ordering. The app reconstructs the full CCD in its temporary directory. Allow 0.6 GiB of temporary space for the CCD. The remote Dockerfile uses the complete prefix directly.
