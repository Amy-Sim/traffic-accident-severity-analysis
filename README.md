# US Traffic Accident Severity Analysis

**Applied Machine Learning | Data Mining | Large-Scale Data Analysis**

An end-to-end machine learning project investigating traffic-impact severity in the United States using weather, road, geographic, and temporal characteristics. The project combines supervised classification, feature importance analysis, anomaly detection, and unsupervised clustering to evaluate predictive performance and explore accident patterns.

Developed as a team project for CMPT 455 (Data Mining) at Simon Fraser University.

## Project at a glance

|      Dataset size | Analysis sample | Encoded predictors | Classifiers | Clustering methods |
| ----------------: | --------------: | -----------------: | ----------: | -----------------: |
| 7,728,394 records | 500,000 records |           108 → 76 |           6 |                  2 |

**Technology stack:** Python · pandas · NumPy · SciPy · scikit-learn · LightGBM · Matplotlib · seaborn · joblib · Jupyter · Kaggle · Git

## Research objectives

- **Severity classification (R1):** Predict four traffic-impact severity classes and evaluate performance across classes.
- **Feature analysis (R2):** Identify influential predictors and investigate descriptive associations and model sensitivity.
- **Clustering (R3):** Explore accident profiles and compare centroid-based and density-based clustering.

## Technical approach

```mermaid
flowchart TD
    A[US Accidents dataset] --> B[EDA and preprocessing]
    B --> C[500K analysis sample and preprocessing artifacts]
    C --> D[Classification and model evaluation]
    C --> E[Unsupervised clustering]
    D --> F[Permutation importance and ablation]
    E --> G[Cluster profiling and post-hoc severity analysis]
```

| Stage                  | Methods and implementation                                                                                                                    |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Data preparation       | Exploratory analysis, preprocessing, training-only mutual information ranking, and dimensionality reduction experiments using PCA             |
| Anomaly detection      | kNN-distance and Local Outlier Factor (LOF), with visual and descriptive analysis of detected outliers                                        |
| Classification         | Logistic Regression, Decision Tree, Linear SVM, Random Forest, AdaBoost, and LightGBM; individual and ensemble experiments                    |
| Model evaluation       | Shared stratified five-fold cross-validation, out-of-fold predictions, hyperparameter tuning, confusion matrices, and multiclass ROC analysis |
| Feature interpretation | Individual and grouped permutation importance, Year ablation, and feature interaction experiments                                             |
| Clustering             | MiniBatchKMeans and DBSCAN; silhouette analysis, stability checks, noise analysis, PCA projections, and geographic profiles                   |

## Evaluation and analytical highlights

- Reduced the encoded predictor space from **108 to 76** using mutual information ranking fitted on training data only.
- Prioritized **Macro-F1** to evaluate performance across severity classes rather than relying solely on overall accuracy. Additional metrics include balanced accuracy, class-wise scores, and ROC-AUC.
- Used shared stratified folds to support comparable base-model evaluations. Separate ensemble experiments used a provisional 100K holdout protocol.
- Explored MiniBatchKMeans on **500,000 observations** and compared K-Means and DBSCAN on a shared **20,000-observation sample**.
- Excluded Severity from clustering inputs and examined its association with clusters afterward, keeping the clustering task unsupervised.
- Completed all three final notebooks in the Kaggle CPU environment, with saved outputs available for inspection.

## Executed notebooks

The following notebooks contain saved results, figures, and documented implementation. They can be inspected without rerunning the entire pipeline.

| Notebook | Contents                                                                                      | Executed Kaggle notebook                                                                    |
| -------- | --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| N01      | EDA, preprocessing, feature selection, and outlier detection                                  | [View Notebook 01](https://www.kaggle.com/code/amys17/01-final-01-eda-preprocessing-kaggle) |
| N02      | Classification, cross-validation, hyperparameter tuning, ROC analysis, and feature importance | [View Notebook 02](https://www.kaggle.com/code/amys17/00-final-02-classification-kaggle)    |
| N03      | K-Means, DBSCAN, clustering evaluation, and comparative analysis                              | [View Notebook 03](https://www.kaggle.com/code/amys17/00-final-03-clustering-kaggle)        |

## Repository notebooks

| ID  | Notebook filename                            |
| --- | -------------------------------------------- |
| N01 | `00_FINAL_01_EDA_Preprocessing_Kaggle.ipynb` |
| N02 | `00_FINAL_02_classification_Kaggle.ipynb`    |
| N03 | `00_FINAL_03_clustering_Kaggle.ipynb`        |

Other numbered notebooks, if present, document earlier development experiments. The three notebooks above constitute the final Kaggle workflow.

## Dataset and reproducibility

**Dataset:** [US Accidents (2016–2023)](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents) by Sobhan Moosavi (`US_Accidents_March23.csv`). Raw and generated datasets are not bundled with the final notebooks. Additional dataset background is available in `data/data_info.md`.

### Run on Kaggle

1. Create a Kaggle notebook and import N01. Use **Add Input** to attach the US Accidents dataset. Select CPU (Accelerator: None), then run all cells in order.
2. Save N01 using **Save Version → Save & Run All (Commit)**. Wait for a successful version and verify its Output tab contains `cmpt455_project/data/processed/` and the required files below.
3. Create separate Kaggle notebooks for N02 and N03 and import the respective files. In each, use **Add Input** to attach the successful N01 notebook output. The original dataset need not be attached again.
4. Run the setup cell of each notebook to confirm the input paths, then run all cells top to bottom using CPU. N02 and N03 can run independently after N01; N02 is not required by N03. Save successful versions with **Save & Run All (Commit)** and check their Output tabs.

| Notebook | Required input                                                               | Generated output location                                                               |
| -------- | ---------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| N01      | `US_Accidents_March23.csv`                                                   | `/kaggle/working/cmpt455_project/data/processed/` and `results/` under the project root |
| N02      | `US_Accidents_sample_500k.csv` from N01                                      | `/kaggle/working/cmpt455_project/` (corrected sample, folds, model results, figures)    |
| N03      | `X_train_scaled.npz`, `y_train.csv`, `preprocessing_objects.joblib` from N01 | `/kaggle/working/data/` and `/kaggle/working/results/`                                  |

N03 optionally checks `sample_indices_500k.npy` and the corrected classification sample when available. The corrected sample is not a required dependency. Kaggle inputs are read-only; generated files are written under `/kaggle/working`.

### Environment and runtime

The notebooks use Python, NumPy, pandas, SciPy, scikit-learn, matplotlib, seaborn, joblib and LightGBM, together with standard-library modules. Use the Kaggle CPU environment and retain the fixed seeds and shared folds specified in the notebooks. N01 records approximately 14.3 minutes and N02 approximately 266.3 minutes in their saved output logs; actual runtime depends on resources. N02 is computationally intensive. Minor numerical differences can occur across library versions and hardware.

## Limitations and future work

- A controlled comparison of all 108 predictors against the selected 76 predictors was not performed; the Year and interaction ablations address narrower questions.
- Cross-validation and provisional holdout results should be interpreted separately because their evaluation protocols differ.
- The direct clustering comparison uses a smaller shared sample; its results should not be treated as a full-dataset DBSCAN evaluation.
- Feature importance and descriptive associations do not establish causality.

## Final report

The five-page final report documents the experimental results, figures, interpretation, and limitations.

<!-- Add the PDF link here once its repository path is confirmed. Example: [Read the final report (PDF)](reports/Final_Report.pdf) -->

## Team and contributions

This is a collaborative academic project (Amy Sim and Darine Abdelmotalib). The notebooks and final report document the team’s work; the results above are project-level outcomes.
