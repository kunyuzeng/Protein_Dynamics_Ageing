# Public benchmarks

[Refold Eval](https://kunyuzeng.github.io/Protein_Dynamics_Ageing/) · [Download code and results](./Public%20Protein%20Benchmarks.zip)

Each analysis answers a different question. The table keeps its original task, metric, and denominator.

| Analysis | Evaluation set | Comparator | Result |
| :---: | :---: | :---: | :---: |
| [Mouse STEPP LiP neighbor imputation](./stepp-neighbor-metrics.csv) | 294 hidden sites in 34 proteins | Other measured sites in the protein | MAE 0.09507 for the mean vs. 0.11210 for the nearest 3D neighbor |
| [Mouse assembly occlusion](./assembly-occlusion-metrics.csv) | 371 sites in 61 proteins | Single-chain reference | Pair accuracy 45.59% vs. 43.68% after adding assembly occlusion |
| [Mouse brain SPROX](./sprox-stability-metrics.json) | 1,346 peptides in 656 proteins | Training fold median | MAE 0.10694 M vs. 0.10761 M for sequence ridge |

### Reproduce

- **STEPP LiP neighbors:** unzip the bundle, enter `stepp-neighbors/`, and run `python evaluate.py`. It uses the curated site-level input and coordinate mapping in that folder, with NumPy and pandas. The task hides a site and estimates it from other measured sites in the same protein. The source is [Bailey et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10164353/), [Table S7](https://doi.org/10.1021/jasms.2c00248.s008), and [RCSB PDB](https://www.rcsb.org/).
- **Assembly occlusion:** enter `assembly-occlusion/` and run `python evaluate.py` with NumPy, pandas, SciPy and scikit-learn. It uses the frozen fold table and geometry in the bundle. The optional reconstruction scripts fetch the original RCSB coordinates. The score tests an extra feature computed from static assemblies for the same public STEPP LiP dataset.
- **SPROX:** enter `sprox/` and run `python run.py Table_S3.xlsx Table_S4.xlsx mouse_sp.fasta.gz output_dir`. Obtain the original tables from [BioStudies](https://www.ebi.ac.uk/biostudies/studies/S-EPMC5296835) and reviewed mouse sequences from [UniProt](https://www.uniprot.org/proteomes/UP000000589). See the hashes in the metrics JSON. Requires NumPy, pandas, SciPy, openpyxl and scikit-learn. The target is the age contrast in denaturant midpoint (M), following the public data from [Roberts et al.](https://doi.org/10.1021/acs.jproteome.6b00927).

The rat refolding comparison remains on the [tool page](https://kunyuzeng.github.io/Protein_Dynamics_Ageing/#benchmark).
