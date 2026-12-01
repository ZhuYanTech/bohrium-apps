# Use SMILES to PDB

Convert a small-molecule SMILES string to one 3D conformer and write its atomic coordinates to PDB.

## Inputs

1. Paste one SMILES per line or upload a single `.txt`, `.csv`, `.tsv`, `.smi`, or `.smiles` file. Use either input method.
2. To name a line, use `name<TAB>SMILES`, for example `ethanol`, one tab, and `CCO`. CSV and TSV may also use a `smiles` header plus an optional `name`, `id`, `title`, or `compound` column.
3. Submit up to 10 entries per run, with a 50 MiB file limit. Each molecule can contain up to 300 heavy atoms. Wildcard and query atoms cannot be embedded.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Add explicit hydrogens | On | Add hydrogen atoms before coordinate generation. |
| Optimize geometry | On | Refine the embedded coordinates with the Universal Force Field (UFF) for up to 500 iterations. Turn it off to keep the initial conformer. |

## Results

Each successful entry produces a separate `.pdb` file. Its filename is based on the submitted name or the entry number. See `run.log` for the settings, per-entry results, and failure details. If parsing or embedding fails for one entry, the remaining entries are still processed.

Protonation, tautomeric form, salt fragments, and stereochemistry follow the input. The tool generates one conformer per molecule. Choose SDF when you need bond orders, formal charges, or other molecular properties. PDB coordinates can be opened in a general 3D viewer.
