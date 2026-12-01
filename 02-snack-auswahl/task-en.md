# Snack Selection

## Goal

Filter a list of dictionaries. Work directly in `starter.py`.

## Task

1. Write a function named `find_vegetarian`. The function takes a list of snacks. It returns a new list of vegetarian snacks (dictionaries).
2. Write a function named `find_by_category`. The function takes a list of snacks and a category as a string. It returns a new list of the snacks (dictionaries) that match the given category.
3. Call the functions with the prepared data.
4. Output the names from the result lists as shown in the example.
5. Also test the second function with `"Backware"`.

The filter functions do not use `print()`. You can find the pattern in the [cheat sheet](../listen-dictionaries-cheatsheet-en.md).

## Expected output

```text
Vegetarian:
- Apfel
- Käse-Sandwich
- Croissant

Category Snack:
- Käse-Sandwich
- Schinken-Sandwich
```

## Done when

- both functions return a new list
- three vegetarian snacks and two snacks in the `Snack` category appear
- the original list remains unchanged
