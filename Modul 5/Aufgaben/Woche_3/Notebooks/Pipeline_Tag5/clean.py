"""Bereinigung und Zusammenführung der Bestelldaten."""

import pandas as pd

from config import MWST


def clean_data(df):
    """Entfernt Stornos und vereinheitlicht Datentypen."""
    df = df[df["status"] != "storniert"].copy()

    df["preis_eur"] = df["preis_eur"].str.replace(
        ",", ".", regex=False
    )
    df["preis_eur"] = df["preis_eur"].astype(float)
    df["datum"] = pd.to_datetime(df["datum"])

    df["umsatz_brutto"] = (
        df["menge"] * df["preis_eur"] * (1 + MWST)
    )

    return df


def merge_data(datasets):
    """Führt Datensätze zusammen und entfernt Duplikate."""
    df = pd.concat(datasets, ignore_index=True)
    df = df.drop_duplicates(subset=["bestell_id"], keep="first")
    df = df.sort_values("bestell_id").reset_index(drop=True)

    return df
