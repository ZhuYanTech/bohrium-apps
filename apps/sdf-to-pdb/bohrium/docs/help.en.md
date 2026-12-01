# User guide

Upload one SDF, SD or MOL file, or paste its text. The input limit is 50 MiB.

| Option | Default and effect |
| --- | --- |
| PDB header | On. Adds descriptive records before the coordinates. |
| Connectivity | On. Retains the CONECT records written by the converter. |
| Chain ID and residue name | A and UNL. Use one letter A–Z for the chain and one to three letters or digits for the residue name. |
| Atom records | auto writes HETATM. Select atom for ATOM records. |
| Multiple molecules | models separates molecules with MODEL records. chains assigns sequential chain IDs. residues increments residue numbers on one chain. |
| Add hydrogens, generate 3D coordinates, center | All off. Generating three-dimensional coordinates rebuilds the coordinates and may change an existing conformation. |

Download `converted.pdb` and `conversion-log.txt`. The log records settings, molecule and atom counts and conversion messages. Flat input retains its original coordinates when 3D generation is off.
