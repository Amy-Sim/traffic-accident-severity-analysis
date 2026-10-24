"""
02_preprocessing.py

This script contains only the finalized preprocessing decisions from 02_preprocessing.ipynb. Exploratory analysis and diagnostic tables remain
in the notebook.

Usage:
    python 02_preprocessing.py

Expected project structure:
    project/
    ├── data/
    │   ├── raw/US_Accidents_March23.csv
    │   └── processed/
    ├── notebok/
    │   ├── 01_data_understanding_darine.ipynb
    │   ├── 01_data_understanding.ipynb
    │   └── 02_preprocessing.ipynb
    │
    └── src/
        └── 02_preprocessing.py
"""

from pathlib import Path
import numpy as np
import pandas as pd


# ---------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------

DATA_PATH = Path("../data/raw/US_Accidents_March23.csv")
PROCESSED_DIR = Path("../data/processed")
OUTPUT_PATH = PROCESSED_DIR / "US_Accidents_cleaned.csv"
DECISION_PATH = PROCESSED_DIR / "preprocessing_feature_decisions.csv"


# ---------------------------------------------------------------------
# Columns
# ---------------------------------------------------------------------
