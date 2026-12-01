# Usage

## Supply a short educational peptide

Paste a plain sequence or a single FASTA record, or upload a UTF-8 `.fasta`, `.fa`, or `.txt` file up to 1 MB. The sequence must contain 1–30 residues from the 20 canonical amino acids. Only one input is needed. The model uses the letters in the order supplied. For a simple example, paste `AGAGAG`.

## Select a conformation

| Preset | Model geometry |
| --- | --- |
| `extended` (default) | PeptideBuilder's library-defined extended geometry |
| `alpha-helix` | Uniform backbone angles φ = −60° and ψ = −40° |
| `beta-strand` | Uniform backbone angles φ = −120° and ψ = 140° |

The last residue receives an OXT oxygen atom by default. The C–OXT bond length is fixed at 1.23 Å when this option is enabled.

## Read the results

Download `peptidebuilder_structure.pdb` and open it in a molecular viewer. Download `peptidebuilder_summary.csv` to see the identifier, residue count, preset, uniform angles where applicable, terminal oxygen setting, and atom count. Scalar angle cells are blank for the library-defined extended preset.

The coordinates depict an idealized model for the chosen preset. A peptide's experimentally observed conformation depends on its actual environment.
