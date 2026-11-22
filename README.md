# CMPT 455 Group Project

# US Accidents: Severity Classification, Feature Analysis, and Clustering

**CMPT 455 - Data Mining | Group Project**

This project analyzes the **US Accidents (2016–2023)** dataset to study three research questions:

- **R1 - Classification:** How effectively can traffic-impact severity (classes 1–4) be classified from weather, road, location, and time-related features?
- **R2 - Feature analysis:** Which predictors are most influential for severity classification, and what descriptive associations appear in the data?
- **R3 - Clustering:** Do accidents form meaningful groups based on these characteristics, and how do K-Means and DBSCAN compare?

## Final submission: three notebooks

Run the notebooks **in the order below**. The ZIP submission contains these three `.ipynb` files and this README; it **does not contain datasets**.

| Order | Notebook                               | Contents                                                                                                                                                                                  |
| ----- | -------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1     | `01_final_sub_EDA_Preprocessing.ipynb` | Exploratory data analysis, cleaning, feature engineering, encoding/scaling, feature selection, and outlier detection. Generates the intermediate files needed by R1–R3.                   |
| 2     | `02_final_sub_classification.ipynb`    | R1: corrected 500K sample, shared stratified five-fold assignments, individual classifiers, averaging/stacking, comparisons and figures. R2: permutation importance and feature analysis. |
| 3     | `03_final_sub_clustering.ipynb`        | R3: reconstructs the 500K clustering features, evaluates MiniBatchKMeans and DBSCAN, compares the algorithms, and examines cluster characteristics and Severity post hoc.                 |

The numbered source notebooks also remain in the GitHub repository as **development history**. They are not additional notebooks to run for the final submission.

## Repository layout

```text
cmpt455_groupProject/
├── README.md                              # Project overview and run instructions
├── data/
│   ├── data_info.md                       # Dataset source and description
│   ├── raw/
│   │   └── US_Accidents_March23.csv       # Download separately; not submitted
│   ├── processed/                         # Generated preprocessing outputs
│   │   ├── US_Accidents_sample_500k.csv
│   │   ├── US_Accidents_sample_500k_corrected.csv
│   │   ├── cv_fold_assignments.csv
│   │   ├── X_train_scaled.npz
│   │   ├── y_train.csv
│   │   └── preprocessing_objects.joblib
│   ├── r3_clustering_500k.csv             # Generated R3 feature matrix
│   └── r3_severity_labels_500k.csv        # Labels for post-hoc analysis
├── notebook/
│   ├── 01_final_sub_EDA_Preprocessing.ipynb
│   ├── 02_final_sub_classification.ipynb
│   ├── 03_final_sub_clustering.ipynb
│   ├── [other numbered notebooks]         # Original experiments / development
│   └── _archive/                          # Archived work
└── results/
    ├── R1/                                # Classification tables and figures
    ├── R2/                                # Feature analysis outputs
    ├── R3_KMeans_revised/                 # K-Means results
    ├── R3_DBSCAN/                         # DBSCAN results
    ├── R3_Comparison/                     # Direct comparison figures and tables
    └── [model-specific folders]           # Classifier CV and tuning outputs
```

_The tree is abbreviated; generated files and historical notebooks are omitted. The `.npz`, `.csv`, and `.joblib` entries are **expected local outputs**, not files included in the submission ZIP._

## Dataset setup

1. Download **US Accidents (2016-2023)** by Sobhan Moosavi from [Kaggle](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents).
2. Extract `US_Accidents_March23.csv` into `data/raw/` as shown above. The original dataset has approximately **7.73 million records** and is not included in the ZIP or repository.

**For detailed information about the dataset, including its source, features, and download instructions, see the [Data Documentation](data/data_info.md).**

The original dataset is not included in the GitHub repository or final submission ZIP because of its size.

## Environment and execution

Use a Python environment with Jupyter and the libraries imported by the notebooks, including **NumPy, pandas, SciPy, scikit-learn, matplotlib, seaborn, joblib, LightGBM, and XGBoost** (plus any other imports indicated by the notebooks). Install the relevant packages into the same Jupyter kernel before running.

**Run from the `notebook/` directory** so the relative paths such as `../data/` and `../results/` resolve correctly:

```bash
cd cmpt455_groupProject/notebook
jupyter notebook
```

Open and run **Notebook 01 → Notebook 02 → Notebook 03**, each **top to bottom** in a fresh kernel. Do not skip data-preparation cells. The pipeline creates intermediate files under `data/processed/` and `data/`, and saves evaluation outputs under `results/`.

**Important dependencies:** Notebook 02 reads `data/processed/US_Accidents_sample_500k.csv` and creates its corrected version and shared fold assignments. Notebook 03 reads `data/processed/X_train_scaled.npz`, `y_train.csv`, and `preprocessing_objects.joblib` to reconstruct the 108-feature clustering representation; it then writes the R3 CSVs. If any of these files are missing, rerun Notebook 01 first. Notebook 03 also uses the corrected 500K sample for an alignment check, so run Notebook 02 before it.

**Resources and reproducibility:** Processing 7.73 million records and fitting multiple models can require substantial RAM and runtime. Fixed seeds and shared fold assignments are used where specified in the notebooks; minor floating-point differences may occur across Python/library versions and hardware. The saved notebook outputs and final report should be checked for consistency after a complete run.

## Evaluation summary

- **R1:** Macro-F1 is the primary classification metric; the base models use shared stratified five-fold cross-validation. Ensemble experiments include a separate 100K provisional holdout protocol, which should not be confused with five-fold CV.
- **R2:** Feature importance is evaluated with permutation-based analysis, alongside descriptive comparisons and sensitivity checks.
- **R3:** MiniBatchKMeans is explored on 500K observations; the direct K-Means/DBSCAN comparison uses a shared 20K sample. Severity is **excluded from clustering inputs** and analyzed afterward to interpret the groups.

See the **final report PDF** for results, figures, interpretation, and limitations.
