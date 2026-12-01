"""Speicherung und Auswertung der bereinigten Bestellungen."""

from config import OUTPUT_DIR


def save_orders(df):
    """Speichert die bereinigten Bestellungen als Parquet."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    df.to_parquet(OUTPUT_DIR / "bestellungen_woche.parquet")


def save_summary(df):
    """Erstellt eine Umsatzübersicht nach Ländern."""
    summary = df.groupby("land", as_index=False)["umsatz_brutto"].sum()
    summary["umsatz_brutto"] = summary["umsatz_brutto"].round(2)
    summary.to_csv(OUTPUT_DIR / "zusammenfassung.csv", index=False)


def save_top_products(df, land):
    """Erstellt eine Produktauswertung für ein bestimmtes Land."""
    filtered = df[df["land"] == land]
    top = filtered.groupby("produkt", as_index=False)["umsatz_brutto"].sum()
    top = top.sort_values("umsatz_brutto", ascending=False)
    top["umsatz_brutto"] = top["umsatz_brutto"].round(2)
    top.to_csv(OUTPUT_DIR / f"top_produkte_{land}.csv", index=False)
