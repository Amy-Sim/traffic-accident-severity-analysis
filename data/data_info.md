# Data

## US Accidents (2016-2023)

The original dataset is not included in this repository because of its large file size (2.84 GB)

### Source

Dataset: US Accidents (2016-2023)  
Source: Kaggle - US Accidents by Sobhan Moosavi

Download the dataset from Kaggle and place the extracted CSV file in: https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents

Dataset name: US_Accidents_March23.csv

## Local Data Structure

After downloading the dataset:

```text
data/
└── raw/
    └── US_Accidents_March23.csv
```

The `data/raw/` directory is excluded from Git and the original dataset
should not be committed to this repository.

### Dataset Summary

- Records: 7,728,394
- Candidate features: 46
- Target variable: `Severity`
- Target classes: 1-4
- Feature types:
  - Numerical
  - Categorical
  - Boolean
  - Temporal
  - Geographic
