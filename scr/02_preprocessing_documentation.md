# US Accidents - Preprocessing Documentation

## Overview

This document summarizes the finalized preprocessing pipelne derived from `02_preprocessing.ipynb`. The notebook remains in the repository to show the decision making process. `02_preprocessing.py` is the reproducible production version of the finalized transformations.

## Input and output

**Input**
`data/raw.US_Accidents_March23.csv`

This script reads only the 24 candidate columns required by the finalized preprocessing pipeline.

**Outputs**

- `data/processed/US_Accidents_cleaned.csv`
- `data/processed/preprocessing_feature_decisions.csv`
