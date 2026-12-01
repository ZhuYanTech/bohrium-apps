# Peptide digest mass guide

Apply the selected cleavage rule to the input sequence and calculate peptide mass or mass-to-charge ratio. Missed cleavages allow fragments to span theoretical cleavage sites.

## Inputs

Upload FASTA or TXT, paste one protein sequence, or retrieve FASTA by a four-character PDB ID. Use a file for multiple sequences. The mass calculation requires standard amino acids.

## Settings

| Setting | Default | Effect |
| --- | --- | --- |
| Cleavage rule | `trypsin` | Other codes are `trypsin_all`, `lys_c`, `arg_c`, `asp_n`, `glu_c_phosphate`, `glu_c_bicarbonate`, `chymotrypsin`, `pepsin`, `proteinase_k`, `cnbr`, and `formic_acid`. |
| Missed cleavages | 0 | Accepts 0–5. |
| Mass and ion | `mono`, `h` | Choose `mono` or `average`. Ion codes are `h`, `neutral`, `minus_h`, `2h`, and `3h`. |
| Residue modifications | None | Choose `none`, `cam`, `cm`, `vp`, or `acrylamide` for cysteine. Methionine oxidation is off by default. |
| Mass range and sorting | Unrestricted, `position` | Set minimum or maximum mass or m/z. Sort by `position` or `mass`. |

## Output files

`peptides.csv` reports the protein ID, start and end positions, sequence, length, mass or m/z, and missed cleavages. Positions are 1-based. Masses are reported to four decimals.

## Examples

Use `AKR` with default trypsin and singly protonated ion settings. The results are 218.1499 for `AK` and 175.1190 for `R`.

## Interpretation and limitations

Cleavage is based on sequence rules. Actual digestion also depends on conditions and accessibility. Check proton count and charge when comparing multiply charged ions.
