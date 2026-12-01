# Use MOL2 to SMILES

Tripos MOL2 can store molecular graphs, coordinates, atom types, and partial charges. SMILES represents a molecular graph as a line of text for structure registration, deduplication, or molecular property calculation.

## Input

Paste MOL2 content or upload one `.mol2` file. The file or pasted text can contain up to 10 `@<TRIPOS>MOLECULE` records with a 50 MiB limit. The optional job name defaults to `MOL2 to SMILES batch`.

Each record requires `@<TRIPOS>MOLECULE` and `@<TRIPOS>ATOM` sections. A multi-atom record also requires `@<TRIPOS>BOND`, and atom and bond counts must match the records. Coordinates must be finite, and a multi-atom structure must have more than one distinct position. Some legacy MOL2 atom types may be unreadable.

## Conversion

The tool parses the MOL2 graph and checks valence and aromaticity. If direct reading fails, it translates the input to SDF and retries. Ordinary explicit hydrogens are removed before writing canonical isomeric SMILES.

SMILES can encode connectivity, bond orders, aromaticity, formal charge, isotopes, and interpretable stereochemistry. Keep coordinates, Tripos atom types, partial charges, and substructure annotations in the original MOL2. Different toolkits may choose different canonical strings for the same compound. Salt fragments, tautomeric form, and protonation follow the input.

## Output

| File | Contents |
| --- | --- |
| Individual `.smi` file | One line of SMILES for each successful entry. |
| `results.tsv` | Input name, source format, status, SMILES, output filename, and error for each submitted record. |
| `batch.smi.tsv` | Name and SMILES for successful inputs when at least two records convert. |
| `run.log` | Job settings, conversion route, and success and failure counts. |

Common failures include truncated files, inconsistent atom and bond counts, missing connectivity, unsupported atom types, and unsuccessful valence or aromaticity checks. Other records still run after a failure.
