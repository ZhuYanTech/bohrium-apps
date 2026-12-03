# SDF to PDBQT User Guide

## Inputs and settings

- Upload one SDF with 3D coordinates. The limits are ten records and 300 heavy atoms per record.
- Optional JSON configuration accepts the boolean keys flexible_amides, rigid_macrocycles and hydrate. Default values follow Meeko.

## Results and interpretation

Each valid molecule produces one or more PDBQT files. conversion.csv records per-molecule outcomes. Records without readable 3D coordinates are reported as failures.
