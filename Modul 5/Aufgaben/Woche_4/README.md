# Woche 4 – Fehlerresistente Datenpipelines

## Tag 1 – Störungsanalyse und SQLite

### Referenzlauf

- Rohdatensätze: 43
- Bereinigte Bestellungen: 41
- Gesamtumsatz: 7.992,85 EUR
- Deutschland: 28 Bestellungen
- Österreich: 13 Bestellungen

### Störungskatalog

| ID | Störung | Kategorie | Exit-Code |
|---|---|---|---|
| S1 | Fehlende Eingabedatei | Technik | 1 |
| S2 | Fehlende Pflichtspalte | Daten | 1 |
| S3 | Ungültiger Preiswert | Daten | 1 |
| S4 | Unbekannter Ländercode | Stille Datenstörung | 0 |

### Stille Datenstörung

Ein unbekannter Ländercode führte zu einem
Informationsverlust ohne Fehlermeldung.

- Betroffene Bestell-ID: 4014
- Betroffener Datenanteil: 2,44 %
- Nicht zuordenbarer Umsatz: 59,90 EUR

Der Referenzbestand wurde anschließend wiederhergestellt.

### Zusatzübung SQLite

- Tabellenerstellung und Datenimport
- SELECT, WHERE und AND
- COUNT, SUM, AVG, GROUP BY und ORDER BY
- Bedingte UPDATE-Abfragen
- Änderungserkennung und Idempotenz
- Audit-Protokollierung und Transaktionen
- INNER JOIN und LEFT JOIN
- Datenbankintegritätsprüfung

Alle abschließenden Datenbankprüfungen waren erfolgreich.
Die erste Teständerung erfolgte noch ohne Audit-Eintrag.

### Ordnerstruktur

- Notebooks/ - Dokumentation und praktische Übungen
- Daten/ - Eingabedaten
- artefakte/ - Testergebnisse, Parquet und SQLite
- pipeline.py - Ursprüngliche Testpipeline

### Technische Voraussetzungen

- Python
- pandas
- pyarrow
- SQLite3

Die Übungen wurden lokal in Jupyter ausgeführt.
Die Ausführbarkeit nach einem frischen GitHub-Clone
wurde noch nicht geprüft.

### KI-Unterstützung

ChatGPT wurde zur Unterstützung bei der Konzeption,
Implementierung und Fehleranalyse eingesetzt.
Die Ergebnisse wurden durch eigene Ausführung überprüft.

## Tag 2 bis Tag 5

Noch in Bearbeitung.
