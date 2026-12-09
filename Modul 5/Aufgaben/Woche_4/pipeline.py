"""Mini-Pipeline des Onlineshops — Stand Ende Woche 3.

Drei Schritte, wie ihr sie in Woche 3 gebaut habt: ingest → clean → store.
Im Normalfall läuft sie sauber durch. Heute (W4/T1) ist sie der Patient:
Wir spielen den Störungskatalog durch und beobachten, WIE sie kaputtgeht —
robust gemacht wird sie ab morgen (T2–T5).

Aufruf:   python pipeline.py [eingangsdatei.csv]
Default:  bestellungen_eingang.csv
Ergebnis: bestellungen_clean.parquet + Kurz-Report auf der Konsole
"""

import sys

import pandas as pd

LAND_MAPPING = {"DE": "DE", "de": "DE", "Deutschland": "DE",
                "AT": "AT", "at": "AT", "Österreich": "AT"}


def ingest(pfad: str) -> pd.DataFrame:
    """Schritt 1 — Rohdaten einlesen (Woche 3: kam per API/Export)."""
    df = pd.read_csv(pfad)
    print(f"INGEST  {len(df)} Zeilen aus {pfad}")
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Schritt 2 — Bereinigung (die Bausteine aus Woche 1/2)."""
    df = df.drop_duplicates()
    iso = pd.to_datetime(df["datum"], format="%Y-%m-%d", errors="coerce")
    de = pd.to_datetime(df["datum"], format="%d.%m.%Y", errors="coerce")
    df["datum"] = iso.fillna(de)
    df["preis_eur"] = df["preis_eur"].str.replace(",", ".", regex=False).astype(float)
    df["land"] = df["land"].map(LAND_MAPPING)
    print(f"CLEAN   {len(df)} Zeilen nach Bereinigung")
    return df


def store(df: pd.DataFrame) -> None:
    """Schritt 3 — sauberen Stand speichern + Report."""
    df.to_parquet("bestellungen_clean.parquet")
    umsatz = (df["menge"] * df["preis_eur"]).sum()
    print(f"STORE   {len(df)} Zeilen → bestellungen_clean.parquet")
    print(f"REPORT  Umsatz {umsatz:.2f} € · Zeitraum "
          f"{df['datum'].min():%d.%m.%Y}–{df['datum'].max():%d.%m.%Y} · "
          f"Länder {df['land'].value_counts().to_dict()}")


if __name__ == "__main__":
    eingang = sys.argv[1] if len(sys.argv) > 1 else "bestellungen_eingang.csv"
    store(clean(ingest(eingang)))
