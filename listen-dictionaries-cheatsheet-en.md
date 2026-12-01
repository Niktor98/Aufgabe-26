# Cheat Sheet: Lists and Dictionaries

## One dictionary

A dictionary stores related values under keys.

```python
city = {
    "name": "Berlin",
    "country": "Germany",
    "visited": False,
}
```

### Reading and changing values

```python
print(city["name"])

city["visited"] = True
city["rating"] = 5
```

- `city["name"]` reads a value.
- An assignment changes an existing value.
- Assigning to a new key adds it to the dictionary.

## A list of dictionaries

```python
cities = [
    {"name": "Berlin", "visited": True},
    {"name": "Oslo", "visited": False},
]
```

With a `for` loop, each iteration gives you one complete dictionary:

```python
for city in cities:
    print(city["name"])
```

## Filtering

Filtering creates a new list containing the matching entries.

```python
def find_unvisited(cities):
    result = []

    for city in cities:
        if city["visited"] == False:
            result.append(city)

    return result
```

The original list remains unchanged.

## Aggregating

Aggregating combines many entries into one result.

### Counting entries

```python
def count_visited(cities):
    count = 0

    for city in cities:
        if city["visited"] == True:
            count += 1

    return count
```

### Adding numbers

```python
def calculate_total_days(trips):
    total = 0

    for trip in trips:
        total += trip["days"]

    return total
```

## Important

- Do not use `list` as a parameter name. Names such as `items`, `books`, or `products` are clearer.
- A filter function usually returns a list.
- An aggregation function returns a value such as a number.
- Only use `print()` inside a function when that function is explicitly responsible for output.
