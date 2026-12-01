"""Zentrale Konfiguration der Bestellpipeline."""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Unterstützt lokale Struktur und GitHub-Ordnerstruktur
RAW_DIR = BASE_DIR.parent

if (BASE_DIR.parent.parent / "Daten").is_dir():
    RAW_DIR = BASE_DIR.parent.parent / "Daten"

OUTPUT_DIR = BASE_DIR / "output"

MWST = 0.19

INPUT_FILES = [
    "bestellungen_2026-03-16.csv",
    "bestellungen_2026-03-17.csv",
    "bestellungen_2026-03-18.csv",
]

API_KEY = os.getenv("SHOP_API_KEY")
