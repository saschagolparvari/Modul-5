"""Einlesen der Rohdaten."""

import pandas as pd

from config import RAW_DIR, INPUT_FILES


def load_data():
    """Liest die konfigurierten CSV-Dateien ein."""
    datasets = []

    for filename in INPUT_FILES:
        df = pd.read_csv(RAW_DIR / filename)
        datasets.append(df)

    return datasets
