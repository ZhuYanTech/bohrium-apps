# OpenFold3 User Guide

## Molecule inputs

| Input | Format and limits |
| --- | --- |
| Protein chain A | Choose one input: paste a protein sequence, enter a four-character PDB ID, or upload a `.pdb` or `.ent` file. The maximum is 1,600 residues. Structure files supply the sequence of the first protein chain. |
| Ligand B | Optional. Choose one input: SMILES, a `.sdf`, `.mol`, or `.mol2` file, or a PubChem compound ID. |
| DNA chain C | Optional. Paste a sequence using A, T, G, C, and N. |
| RNA chain D | Optional. Paste a sequence using A, U, G, C, and N. |
| Protein residue modifications | Optional. Give a one-based sequence position and a chemical component code, such as `3:SEP`. Separate multiple entries with commas. |
| Precomputed multiple sequence alignment (MSA) | Optional. Upload an `.a3m` whose first sequence matches the input protein. Leave Generate MSA enabled. The app uses the uploaded alignment. |

## Prediction settings

| Setting | Default and behavior |
| --- | --- |
| Model seeds | Default 1, range 1–5. Each seed initializes independently. |
| Diffusion samples per seed | Default 5, range 1–10. More samples increase compute time. |
| Random seed | Blank by default. Enter a nonnegative integer to fix random initialization. |
| Output structure format | CIF by default. PDB is also available. |
| Generate MSA | On by default. ColabFold searches for alignments when no file is supplied. Turn it off for a single-sequence run. |
| Use templates | On by default. Template search depends on automatic MSA generation. |
| Pocket constraint | Optional and requires a ligand. Use a form such as `B\|A:45,A:46\|4.0` for the ligand chain, protein residue positions, and maximum distance. The default distance is 4.0 Å. |
| Output directory | Defaults to `./openfold3-output`. |

## Example and outputs

Use PDB ID `1UBQ` or paste its ubiquitin sequence. For an entry-point check, disable Generate MSA and Use Templates to run without the external alignment service.

| File | Purpose |
| --- | --- |
| `predicted.cif` or `predicted.pdb` | Structure with the highest sample ranking score. |
| `summary.csv` | Confidence, ranking scores, and clash flags for each seed and sample. |
| `report_zh.md` | Chinese interpretation report. |
| `query.json` and `runner.yml` | Model input and run configuration. |
| `openfold3_raw/` | Native outputs, including structures and confidence data for individual samples. |

Use predicted local confidence (pLDDT) to identify low-confidence residues. Use the predicted template modeling score (pTM) to assess the global fold and interface confidence (ipTM) to assess the arrangement of chains. Interpret the scores alongside visual inspection and available experimental evidence.
