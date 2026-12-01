# Kursdaten-Werkstatt

## Ziel

Verarbeite denselben Datensatz mit mehreren kleinen Funktionen. Arbeite direkt in `starter.py`.

## Erwartete Ausgabe

```text
Alle Namen: ['Mariam', 'Alex', 'Liudmyla', 'Rufus']
Thema Python:
- Mariam
- Liudmyla
Anwesend vorher: 2
Anwesend nachher: 3
```

## Aufgabe

Schreibe und teste diese Funktionen nacheinander:

1. `get_names(participants)` gibt eine Liste mit allen Namen zurück.
2. `find_by_topic(participants, topic)` gibt passende Dictionaries als neue Liste zurück.
3. `count_present(participants)` gibt die Anzahl der anwesenden Personen zurück.
4. `mark_present(participants, name)` sucht eine Person und setzt `present` auf `True`.

Teste den Filter mit `"Python"`. Rufe danach `mark_present(participants, "Liudmyla")` auf und baue die erwartete Ausgabe nach.

Hilfe findest du im [Cheat-Sheet](../listen-dictionaries-cheatsheet-de.md).

## Fertig, wenn

- alle vier Namen und beide Personen mit dem Thema Python erscheinen
- die Anzahl der Anwesenden von `2` auf `3` steigt
- alle Funktionen mit der übergebenen Liste arbeiten
