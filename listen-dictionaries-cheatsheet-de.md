# Cheat-Sheet: Listen und Dictionaries

## Ein Dictionary

Ein Dictionary speichert zusammengehörige Werte unter Schlüsseln.

```python
city = {
    "name": "Berlin",
    "country": "Deutschland",
    "visited": False,
}
```

### Werte lesen und verändern

```python
print(city["name"])

city["visited"] = True
city["rating"] = 5
```

- Mit `city["name"]` liest du einen Wert.
- Eine Zuweisung verändert einen vorhandenen Wert.
- Ein neuer Schlüssel wird durch eine Zuweisung ergänzt.

## Eine Liste aus Dictionaries

```python
cities = [
    {"name": "Berlin", "visited": True},
    {"name": "Oslo", "visited": False},
]
```

Mit einem `for`-Loop erhältst du in jedem Durchlauf ein vollständiges Dictionary:

```python
for city in cities:
    print(city["name"])
```

## Filtern

Beim Filtern entsteht eine neue Liste mit den passenden Einträgen.

```python
def find_unvisited(cities):
    result = []

    for city in cities:
        if city["visited"] == False:
            result.append(city)

    return result
```

Die ursprüngliche Liste bleibt dabei unverändert.

## Aggregieren

Beim Aggregieren werden viele Einträge zu einem Ergebnis zusammengefasst.

### Einträge zählen

```python
def count_visited(cities):
    count = 0

    for city in cities:
        if city["visited"] == True:
            count += 1

    return count
```

### Zahlen addieren

```python
def calculate_total_days(trips):
    total = 0

    for trip in trips:
        total += trip["days"]

    return total
```

## Wichtig

- Nutze als Parameter nicht den Namen `list`. `items`, `books` oder `products` sind verständlicher.
- Eine Filterfunktion gibt meistens eine Liste zurück.
- Eine Aggregationsfunktion gibt zum Beispiel eine Zahl zurück.
- Gib innerhalb einer Funktion nur dann etwas mit `print()` aus, wenn die Funktion ausdrücklich für die Ausgabe zuständig ist.
