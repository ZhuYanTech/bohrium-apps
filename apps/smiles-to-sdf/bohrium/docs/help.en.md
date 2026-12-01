# Use SMILES to SDF

Generate one 3D conformer for a small molecule and export its coordinates and bond information in SDF.

## Inputs

1. Paste one SMILES per line or upload a single `.txt`, `.csv`, `.tsv`, `.smi`, or `.smiles` file. Use either input method.
2. To name an entry, use `name<TAB>SMILES`, for example `ethanol`, one tab, and `CCO`. For CSV or TSV with headers, values come from the `smiles` column and names from an optional `name`, `id`, `title`, or `compound` column. For a two-column file without headers, the name can come before or after the SMILES.
3. Submit up to 5,000 entries per run. The file limit is 50 MiB, and each molecule can contain up to 300 heavy atoms. Wildcard and query atoms cannot be embedded.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Add explicit hydrogens | On | Add hydrogen atoms before coordinate generation. |
| Optimize geometry | On | Refine the embedded coordinates with the Universal Force Field (UFF) for up to 500 iterations. Turn it off to keep the initial conformer. |

## Results

Each successful entry produces a separate `.sdf` file. The molecular title and filename come from the submitted name or entry number. Two or more successes also produce `batch.sdf` with multiple structure records. See `run.log` for the settings, per-entry results, and failure details. If parsing or embedding fails for one entry, the remaining entries are still processed.

The tool generates one conformer per molecule. Protonation, tautomeric form, salt fragments, and stereochemistry follow the input. UFF optimization refines the starting coordinates. Assess conformer distributions and high-precision geometry independently if they matter to the task.
