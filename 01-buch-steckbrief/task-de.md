# Buch-Steckbrief

## Ziel

Lies und verändere ein Dictionary mit eigenen Funktionen. Arbeite direkt in `starter.py`.

## Erwartete Ausgabe

```text
Titel: Tschick
Autor: Wolfgang Herrndorf
Verfügbar: True

Ausgeliehen an: Mariam
Verfügbar: False
```

## Aufgabe

1. Schreibe `show_book(book)`. Die Funktion gibt Titel, Autor und Verfügbarkeit über die passenden Keys aus.
2. Schreibe `borrow_book(book, person)`. Die Funktion setzt `available` auf `False` und ergänzt den Key `borrowed_by`.
3. Rufe zuerst `show_book(book)` und danach `borrow_book(book, "Mariam")` auf.
4. Gib anschließend `borrowed_by` und `available` wie in der erwarteten Ausgabe aus.

Hilfe findest du im [Cheat-Sheet](../listen-dictionaries-cheatsheet-de.md).

## Fertig, wenn

- beide Funktionen das Buch als Parameter erhalten
- `borrow_book()` das vorhandene Dictionary verändert
- deine Ausgabe dem Beispiel entspricht
