# CMPT 455 Group Project

# US Accidents: Severity Classification, Feature Analysis, and Clustering

**CMPT 455 - Data Mining | Group Project**

This project analyzes the **US Accidents (2016-2023)** dataset to study three research questions:

- **R1 - Classification:** How effectively can traffic-impact severity (classes 1-4) be classified from weather, road, location, and time-related features?
- **R2 - Feature analysis:** Which predictors are most influential for severity classification, and what descriptive associations appear in the data?
- **R3 - Clustering:** Do accidents form meaningful groups based on these characteristics, and how do K-Means and DBSCAN compare?

## Executed Kaggle notebooks

All three final notebooks have been executed in the Kaggle CPU environment. The linked notebooks are provided for direct inspection of the code, saved tables, visualizations, evaluation results, and configured input connections.

| Notebook | Contents                                                                                      | Executed Kaggle notebook                                                                    |
| -------- | --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| N01      | EDA, preprocessing, feature selection, and outlier detection                                  | [View Notebook 01](https://www.kaggle.com/code/amys17/01-final-01-eda-preprocessing-kaggle) |
| N02      | Classification, cross-validation, hyperparameter tuning, ROC analysis, and feature importance | [View Notebook 02](https://www.kaggle.com/code/amys17/00-final-02-classification-kaggle)    |
| N03      | K-Means, DBSCAN, clustering evaluation, and comparative analysis                              | [View Notebook 03](https://www.kaggle.com/code/amys17/00-final-03-clustering-kaggle)        |

Existing results can be inspected directly without rerunning the entire pipeline. The required inputs are already configured in the linked notebooks. N01 generates the preprocessing artifacts; N02 and N03 can run independently after N01. For full reproduction, follow the Kaggle execution instructions below.

## Final submission: three notebooks

The ZIP contains the three final notebooks and this README, not the datasets. The submitted notebooks also contain saved execution results for offline inspection.

| ID  | Notebook filename                               |
| --- | ----------------------------------------------- |
| N01 | `00_FINAL_01_EDA_Preprocessing_Kaggle.ipynb` |
| N02 | `00_FINAL_02_classification_Kaggle.ipynb`       |
| N03 | `00_FINAL_03_clustering_Kaggle.ipynb`           |

Other numbered notebooks in the repository are development history, not additional submission notebooks.

## Marking criteria and evidence map

Notebook IDs refer to the exact filenames above. Section titles are provided so the marker can locate the evidence directly. A partial entry identifies a limitation rather than claiming full coverage.

| Criterion (marks)            | Required item                                                | Notebook and section                                                                                                   | Evidence / coverage                                                                                                                        |
| ---------------------------- | ------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Cluster analysis (20)        | One clustering algorithm per team member                     | N03, Part 2: K-Means Clustering; Part 3: DBSCAN Clustering Analysis                                                    | Two algorithms: MiniBatchKMeans and DBSCAN; individual ownership should be confirmed in the report.                                        |
|                              | Visualize clustering results                                 | N03, Part 2 §§7-8, 11.2; Part 3 §10; Part 4 §7                                                                         | PCA projections, cluster profiles, heatmaps, size and geographic comparisons.                                                              |
|                              | Evaluate clustering performance                              | N03, Part 2 §§5-6, 12; Part 3 §§7-8.2; Part 4 §§4, 5.3                                                                 | Silhouette, stability, cluster structure, noise and post-hoc Severity association.                                                         |
| Outlier analysis (15)        | One outlier detection algorithm per team member              | N01, Part 03 §2: Fit distance-based kNN and Local Outlier Factor                                                       | kNN-distance (Darine), LOF (Amy).                                                                                                          |
|                              | Visualize the outliers using plots                           | N01, Part 03 §3: Visualize detected outliers                                                                           | Outlier visualizations and method comparison.                                                                                              |
|                              | Analyze the outliers                                         | N01, Part 03 §4: Interpret outliers and decide whether to keep them                                                    | Feature characteristics, Severity distribution, data quality and retention decision.                                                       |
| Feature selection (10)       | Apply feature selection techniques                           | N01, Part 02 Step 8: Feature Selection Using Mutual Information                                                        | Training-only MI ranking; 108 to 76 encoded predictors. Step 9 separately explores PCA.                                                    |
|                              | Discuss the importance of selected features                  | N01, Part 02 Step 8; N02, R2 §§4-9 and Final R2 Conclusions and Limitations                                            | MI ranking, individual/grouped permutation importance, Year interpretation.                                                                |
|                              | Evaluate the model with and without feature selection        | N02, R2 §§10-11: Ablation - retrain Random Forest without Year; N02, Part II §3: Feature Interaction Experiments       | 76 versus 75 predictors (Year ablation), plus interaction ablation. No direct matched 108-versus-76 MI selection comparison is present.    |
| Classification (30)          | One classification algorithm per team member                 | N02, Part II: Individual classifiers; Part III: Ensemble classifiers                                                   | Logistic Regression, Decision Tree, Linear SVM, Random Forest, AdaBoost, LightGBM; individual ownership should be confirmed in the report. |
|                              | Perform cross-validation                                     | N02, Part I §§1.3-1.4; Parts II-IV                                                                                     | Shared stratified five-fold assignments and OOF predictions.                                                                               |
|                              | Evaluate the models using various metrics                    | N02, Part IV §2; Part VI §§2-4, 6                                                                                      | Macro-F1, accuracy, balanced accuracy, class-wise metrics and ROC-AUC.                                                                     |
|                              | Visualize results using a confusion matrix and ROC curves    | N02, Part VI §5 Figure 1(d); §6 Multiclass ROC Curve and AUC Analysis                                                  | Random Forest confusion matrix, class-wise and macro-average ROC curves, ensemble holdout ROC.                                             |
| Hyperparameter tuning (15)   | Hyperparameter tuning for your methods                       | N02, Part II §§2-4, Decision Tree §§3.2-3.5, SVM §§4.2-4.3; Part III §§3.2, 4.2, 5.2; N03, Part 2 §5 and Part 3 §§5-6  | Classifier tuning, k selection and DBSCAN parameter search.                                                                                |
|                              | Compare the performance of the model before and after tuning | N02, Part II model-specific baseline, final evaluation and discussion sections; Part III §§3.1-3.3, 4.1-4.3, 5.1.1-5.3 | Baseline and tuned cross-validation results.                                                                                               |
| Code readability (10)        | Clean, well-documented Python code in a Git repository       | N01-N03, introductory documentation, Markdown explanations and code comments                                           | Documented notebooks; repository availability must be verified using the final report's GitHub link.                                       |
|                              | Code should be modular, with clear sections for each task    | N01 Parts 01-03; N02 Parts I-VI, R2 and integrated conclusions; N03 Parts 1-4                                          | Task-specific sections and reusable evaluation functions.                                                                                  |
| Code execution (penalty −30) | Code runnable in Google Colab or Kaggle                      | N01-N03, Kaggle setup cells; N01 and N02 final output verification                                                     | Saved execution records: 107/107, 114/114 and 62/62 code cells, respectively; no saved Python error outputs.                               |

## Dataset setup and Kaggle execution

Use [US Accidents (2016-2023)](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents) by Sobhan Moosavi (`US_Accidents_March23.csv`, 7,728,394 records). Do not include the raw or generated datasets in the submission ZIP. See `data/data_info.md` in the repository for dataset background; its local setup instructions describe the earlier local workflow.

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

## Environment and reproducibility

The notebooks use Python, NumPy, pandas, SciPy, scikit-learn, matplotlib, seaborn, joblib and LightGBM, together with standard-library modules. Use the Kaggle CPU environment and retain the fixed seeds and shared folds specified in the notebooks. N01 records approximately 14.3 minutes and N02 approximately 266.3 minutes in their saved output logs; actual runtime depends on resources. N02 is computationally intensive. Minor numerical differences can occur across library versions and hardware.

## Evaluation summary

- **R1:** Macro-F1 is the primary classification metric; the base models use shared stratified five-fold cross-validation. Ensemble experiments include a separate 100K provisional holdout protocol, which should not be confused with five-fold CV.
- **R2:** Feature importance is evaluated with permutation-based analysis, alongside descriptive comparisons and sensitivity checks.
- **R3:** MiniBatchKMeans is explored on 500K observations; the direct K-Means/DBSCAN comparison uses a shared 20K sample. Severity is **excluded from clustering inputs** and analyzed afterward to interpret the groups.

See the **final report PDF** for results, figures, interpretation, and limitations.
