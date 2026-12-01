# Bestellpipeline – Woche 3, Tag 5

## Ziel

Refactoring einer bestehenden Datenpipeline zur
Verbesserung von Wartbarkeit, Sicherheit und Portabilität.
Die fachlichen Ergebnisse bleiben unverändert.

## Projektstruktur

- config.py: Zentrale Konfiguration
- ingest.py: Einlesen der Rohdaten
- clean.py: Bereinigung und Duplikatprüfung
- store.py: Speicherung und Auswertung
- main.py: Zentraler Einstiegspunkt
- requirements.txt: Bibliotheksversionen
- .gitignore: Ausschluss lokaler und sensibler Dateien

## Voraussetzungen

- Python 3.14.8
- Pandas 3.0.6
- PyArrow 26.0.0

## Installation

    python -m pip install -r requirements.txt

## Eingabedaten

Die Pipeline unterstützt zwei Verzeichnisstrukturen:

- Lokal: CSV-Dateien im übergeordneten Verzeichnis
- GitHub: CSV-Dateien unter Woche_3/Daten/

Folgende Eingabedateien werden benötigt:

- bestellungen_2026-03-16.csv
- bestellungen_2026-03-17.csv
- bestellungen_2026-03-18.csv

## Pipeline starten

Im Projektordner folgenden Befehl ausführen:

    python main.py

## Erwartete Ergebnisse

- 108 bereinigte Bestellungen
- 21044.02 EUR Bruttoumsatz
- Vier Ergebnisdateien im Ordner output/
- Drei INFO-Logging-Meldungen

## Sicherheit

Der API-Schlüssel wird über die Umgebungsvariable
SHOP_API_KEY bezogen und nicht im Quellcode gespeichert.
Für die aktuelle CSV-Verarbeitung ist kein Schlüssel nötig.

## Fehlerbehebung

- FileNotFoundError: Eingabedateien und Pfade prüfen.
- ModuleNotFoundError: Abhängigkeiten installieren.
- Abweichende Prüfsummen: Bibliotheksversionen,
  Eingangsdaten und Verarbeitungslogik prüfen.

## Qualitätskontrolle

Die SHA-256-Prüfsummen der Ergebnisdateien werden
mit den Prüfsummen der ursprünglichen Pipeline verglichen.
