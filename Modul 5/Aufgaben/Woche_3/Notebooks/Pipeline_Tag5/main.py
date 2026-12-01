"""Zentraler Einstiegspunkt der Bestellpipeline."""

import logging

from ingest import load_data
from clean import clean_data, merge_data
from store import save_orders, save_summary, save_top_products


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def main():
    """Steuert den vollständigen Ablauf der Datenpipeline."""
    logging.info("Pipeline gestartet")

    datasets = load_data()
    cleaned = [clean_data(df) for df in datasets]
    final_df = merge_data(cleaned)

    logging.info(
        "Bereinigung abgeschlossen: %d Bestellungen",
        len(final_df)
    )

    save_orders(final_df)
    save_summary(final_df)

    for land in ["DE", "AT"]:
        save_top_products(final_df, land)

    logging.info(
        "Pipeline abgeschlossen | Bruttoumsatz: %.2f EUR",
        final_df["umsatz_brutto"].sum()
    )


if __name__ == "__main__":
    main()
