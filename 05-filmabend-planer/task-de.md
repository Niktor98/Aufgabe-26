# Filmabend-Planer

## Ziel

Lagere Funktionen in ein eigenes Modul aus. Arbeite direkt in `starter.py` und erstelle daneben `movie_tools.py`.


## Aufgabe

1. Erstelle eine Datei `movie_tools.py` (direkt bei der `starter.py`) und erstelle folgende Funktionen:
   - `show_movies(movies)` gibt Titel, Genre und Status aus.
   - `find_unwatched(movies)` gibt eine neue Liste von bislang noch nicht gesehenen Filmen zurück.
   - `find_by_genre(movies, genre)` gibt eine neue Liste von Filmen aus einem Genre zurück.
   - `count_watched(movies)` gibt die Anzahl der geschauten Filme zurück.
2. Importiere das Modul oben in `starter.py`:

```python
import movie_tools
```

3. Rufe alle Funktionen aus `starter.py` über `movie_tools.funktionsname(...)` auf.
4. Frage ein Genre mit `input()` ab und zeige die gefilterten Filme.
5. Starte das Programm mit `python3 starter.py` und orientiere dich an der erwarteten Ausgabe.

Die Filmdaten bleiben in `starter.py`. Im Modul gibt es kein `input()`.


## Erwartete Ausgabe

```text
Alle Filme:
- Nordlicht (Drama) - gesehen: True
- Chaos im Café (Komödie) - gesehen: False
- Reise zum Mars (Science-Fiction) - gesehen: False
- Der letzte Bus (Komödie) - gesehen: True
- Signal aus der Tiefe (Science-Fiction) - gesehen: False

Noch nicht gesehen:
- Chaos im Café (Komödie) - gesehen: False
- Reise zum Mars (Science-Fiction) - gesehen: False
- Signal aus der Tiefe (Science-Fiction) - gesehen: False

Gesehene Filme: 2
Nach welchem Genre möchtest du suchen? Komödie

Gefunden:
- Chaos im Café (Komödie) - gesehen: False
- Der letzte Bus (Komödie) - gesehen: True
```


## Bonus: Daten verändern

Wähle eine oder beide Erweiterungen:

- `mark_watched(movies, title)` sucht einen Film nach seinem Titel und setzt `watched` auf `True`.
- `add_movie(movies, title, genre)` erstellt ein neues Dictionary und hängt es mit `watched: False` an die Liste an.

Frage die benötigten Werte in `starter.py` ab.

## Fertig, wenn

- `starter.py` mit `python3 starter.py` gestartet werden kann
- `movie_tools.py` alle vier Hauptfunktionen enthält
- Filterfunktionen neue Listen zurückgeben
- die Ausgabe dem Beispiel entspricht
