# PDB to FASTA guide

Extract sequences chain by chain. Coordinate records and SEQRES records can cover different residues.

## Inputs

Upload a PDB or ENT file or enter a four-character PDB ID. Each chain that matches the selection yields one record.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Sequence source | `observed` | `observed` uses coordinates. `seqres` reads the declared SEQRES records. |
| Molecule type | `all` | Restrict to `protein` or `nucleic` if needed. |
| Chain IDs | All chains | Leave blank for all chains or separate IDs with commas. |
| Missing and modified residues | Gaps off, known modifications included | Filled numbering gaps use X for proteins and N for nucleic acids. Known modified residues can be excluded. |
| Headers and wrapping | `id_chain`, 80 | Use `id_chain`, `title_chain`, or `chain` for headers. Use 0, 60, 80, or 100 characters per line. 0 disables wrapping. |

## Output files

Download `sequences.fasta`. Each header starts with `>` and is followed by the selected chain sequence.

## Examples

Enter `1UBQ` for a 76-residue chain A by default. For a short header and 60-column wrapping, select A and use header `chain` with width 60.

## Interpretation and limitations

Coordinate-derived sequences can omit unresolved residues. SEQRES can include residues without coordinates. A selection with no matching sequence produces an input error.
