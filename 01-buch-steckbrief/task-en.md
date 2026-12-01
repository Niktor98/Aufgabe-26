# Book Profile

## Goal

Read and change a dictionary using your own functions. Work directly in `starter.py`.

## Expected output

```text
Title: Tschick
Author: Wolfgang Herrndorf
Available: True

Borrowed by: Mariam
Available: False
```

## Task

1. Write `show_book(book)`. It outputs the title, author, and availability using the matching keys.
2. Write `borrow_book(book, person)`. It sets `available` to `False` and adds the `borrowed_by` key.
3. First call `show_book(book)`, then call `borrow_book(book, "Mariam")`.
4. Output `borrowed_by` and `available` as shown in the expected output.

The [cheat sheet](../listen-dictionaries-cheatsheet-en.md) can help you.

## Done when

- both functions receive the book as a parameter
- `borrow_book()` changes the existing dictionary
- your output matches the example
