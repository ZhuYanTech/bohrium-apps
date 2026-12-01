# PoseBusters guide

Assess predicted ligand poses for chemical validity, intramolecular geometry, and receptor compatibility. A crystal reference also enables pose comparisons.

## Inputs

A single run requires a predicted ligand. Use SDF, MOL, MOL2, or PDB for the prediction, crystal reference, or receptor. The receptor can also be fetched by a four-character PDB ID. An uploaded receptor takes precedence.

For a batch, upload a ZIP with `mol_pred/` and optional `mol_true/` and `mol_cond/` folders. In each group, index files from 1 in ZIP order. One reference and one receptor can be shared. For per-row inputs, include `pairs.csv` at the ZIP root with `mol_pred,mol_true,mol_cond` columns. Reference and receptor may be blank. Upload multi-line pairing tables in the ZIP.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Validation mode | `auto` | Use `mol`, `dock`, `redock`, `regen`, or `gen`. Supported fast presets end in `_fast`. |
| Custom configuration | Empty | `custom` takes a complete JSON file with `modules`. Its `top_n` takes precedence. |
| Top N poses | All | Take the first N poses in each prediction file. |
| Native report and full diagnostics | `short`, off | Choose `short`, `long`, or `csv`. Full report adds diagnostic columns. |
| Ligand in the receptor | Keep | Remove a named ligand or enable automatic removal if needed. This changes pocket compatibility checks. |

## Output files

Download `results.csv`, `summary.csv`, `report_zh.md`, and run metadata. Batch runs also have per-pair folders. The summary lists passed, failed, and unevaluated checks separately.

## Examples

Use the bundled `1IA1` crystal ligand as prediction and reference, with the supplied receptor file from which the ligand was removed. The `redock` positive control should pass 28 checks.

## Interpretation and limitations

PB-valid requires all expected checks to pass. Checks left unevaluated by missing input do not count as passes. Reference-based RMSD requires a crystal pose. A pass means the pose met the selected quality rules.
