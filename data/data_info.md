# Data

## US Accidents (2016-2023)

This project uses the **US Accidents (2016-2023)** dataset, compiled by Sobhan Moosavi and publicly available on Kaggle. It contains approximately 7.7 million traffic accident records collected across the United States from February 2016 to March 2023.

The dataset was compiled from traffic incident information provided through multiple data sources, including transportation agencies, law enforcement reports, traffic sensors, and other traffic monitoring systems. Each observation represents a reported accident and includes information about its location, time, weather conditions, road environment, and estimated impact on traffic.

### Source and Access

- **Dataset:** US Accidents (2016–2023)
- **Author:** Sobhan Moosavi
- **Platform:** Kaggle
- **Source:** https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents
- **Original CSV:** `US_Accidents_March23.csv`
- **Dataset size:** Approximately 2.84 GB
- **Records:** 7,728,394
- **Columns:** 46, including the target variable

The original dataset is not included in the GitHub repository or final submission ZIP because of its size.

### Dataset Description

The dataset contains the following types of information:

| Category         | Example Features                                                                                               | Description                                                  |
| ---------------- | -------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| Geographic       | `Start_Lat`, `Start_Lng`, `City`, `County`, `State`                                                            | Accident location and regional information                   |
| Temporal         | `Start_Time`                                                                                                   | Date and time when the accident was reported to have started |
| Weather          | `Temperature(F)`, `Humidity(%)`, `Visibility(mi)`, `Wind_Speed(mph)`, `Precipitation(in)`, `Weather_Condition` | Environmental conditions associated with the accident        |
| Road environment | `Junction`, `Crossing`, `Traffic_Signal`, `Stop`, `Railway`, `Roundabout`                                      | Nearby road infrastructure and traffic-control features      |
| Traffic impact   | `Distance(mi)`, `Severity`                                                                                     | Estimated length of road affected and impact on traffic flow |

**Target variable: `Severity`**

Severity is an ordinal variable with four levels (1–4), representing the estimated impact of an accident on traffic flow, rather than injury severity.

- **1:** Short delay to traffic
- **2:** Moderate delay to traffic
- **3:** Significant delay to traffic
- **4:** Severe impact and extended traffic delay

### Data Preparation and Usage

The original dataset is cleaned and preprocessed in `01_final_sub_EDA_Preprocessing.ipynb`, including missing-value handling, feature engineering, encoding, scaling, and dimensionality reduction.

For computational efficiency, the project uses a **500,000-record stratified sample** that preserves the original Severity class proportions.

- **R1 - Classification:** Predict accident Severity using weather, road, geographic, and temporal features.
- **R2 - Feature Importance:** Investigate which predictors contribute most to Severity classification.
- **R3 - Clustering:** Explore accident groupings using weather, road, location, and time-related characteristics. Severity is excluded from clustering inputs and examined afterward for interpretation.

Features unavailable at prediction time, including `End_Time` and accident duration derived from it, are excluded from predictive modeling to reduce data leakage.

### Download and Local Setup

1. Download the dataset from [Kaggle - US Accidents](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents).
2. Extract `US_Accidents_March23.csv`.
3. Place the file in the following directory:

```text
cmpt455_groupProject/
└── data/
    ├── data_info.md
    ├── raw/
    │   └── US_Accidents_March23.csv
    └── processed/
        └── (generated preprocessing outputs)
```

The `data/raw/` directory should remain excluded from Git. Intermediate datasets are generated or used by the project notebooks as described in the main README.

### Limitations

The dataset consists of reported traffic incidents rather than a complete census of all US accidents. Coverage may vary by location, reporting source, and time period. Weather and road attributes describe conditions associated with reported incidents and do not necessarily establish their causes.

Furthermore, `Severity` measures estimated traffic disruption, not injuries, fatalities, or overall accident seriousness. Results should therefore be interpreted in terms of traffic impact rather than physical harm.

For preprocessing details, feature decisions, and exploratory analysis, see `01_final_sub_EDA_Preprocessing.ipynb`.
