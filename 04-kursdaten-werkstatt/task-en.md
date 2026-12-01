# Course Data Workshop

## Goal

Process the same dataset with several small functions. Work directly in `starter.py`.

## Expected output

```text
All names: ['Mariam', 'Alex', 'Liudmyla', 'Rufus']
Topic Python:
- Mariam
- Liudmyla
Present before: 2
Present after: 3
```

## Task

Write and test these functions one at a time:

1. `get_names(participants)` returns a list of all names.
2. `find_by_topic(participants, topic)` returns matching dictionaries as a new list.
3. `count_present(participants)` returns the number of present people.
4. `mark_present(participants, name)` finds a person and sets `present` to `True`.

Test the filter with `"Python"`. Then call `mark_present(participants, "Liudmyla")` and recreate the expected output.

The [cheat sheet](../listen-dictionaries-cheatsheet-en.md) can help you.

## Done when

- all four names and both people with the Python topic appear
- the number of present people increases from `2` to `3`
- all functions work with the provided list
