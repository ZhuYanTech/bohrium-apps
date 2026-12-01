# PROPKA 3 user guide

Upload one PDB, ENT, CIF, or mmCIF structure or enter one public RCSB PDB identifier, such as `1UBQ`. Use exactly one input method. Each job accepts one structure up to 50 MiB, subject to the Bohrium upload limit. CIF/mmCIF is converted to PDB. Convert files with chain identifiers or residue numbers that exceed PDB field widths in advance and retain a mapping.

| Setting | Default | Effect |
| --- | --- | --- |
| Restrict to chains | All chains | Separate IDs with commas or spaces, for example `A,B`. Use `blank` for an empty chain identifier. Unknown chains are logged. If none match, the job stops. |
| Titrate only residues | All recognized groups | Enter `chain:number` selections, such as `A:16 A:18`, separated by commas or spaces. Negative numbers and insertion codes are allowed. Unselected groups are made non-titratable. |
| Show coupled residues | Off | Use the native alternative arrangement for coupled groups. Reported pKa values may change and any coupling notes are preserved. |
| Keep input protons | Off | Keep submitted hydrogen coordinates when the input proton placement is intentional. |
| Target pH | 7.0 | Pass the target pH option to PROPKA. Changing it on its own leaves site pKa values and the default native report unchanged. |
| Folding profile display minimum, maximum, and step | 0, 14, 1 | Select the calculated points displayed in the native folding profile. |
| Stability grid minimum, maximum, and step | 0, 14, 0.1 | Set the pH grid for stability and charge calculations. |

The folding profile can display points evaluated on the stability grid. Use a display step that is an integer multiple of the grid step. pH is limited to 0–14 and the minimum step is 0.01.

- `propka-results.csv` contains structure, group, position, chain, predicted pKa, model pKa, shift, ligand atom type, and coupling note. Missing ligand types or notes are shown as `N/A`.
- `<structure>.pka` is the native report with site rows, determinants, the folding-energy profile, and the charge profile. Coupled mode writes `<structure>_alt_state.pka`.
- `run.log` records actual settings, format conversion, warnings for absent selections, and row count.

To verify the app, use the public ubiquitin structure `1UBQ` with the default settings. Both input methods should list ionizable sites in chain A.

Source: [jensengroup/propka](https://github.com/jensengroup/propka).
