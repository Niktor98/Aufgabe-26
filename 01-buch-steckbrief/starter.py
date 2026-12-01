book = {
    "title": "Tschick",
    "author": "Wolfgang Herrndorf",
    "available": True,
}


def show_book(book):
    print("Titel:", book["title"])
    print("Autor:", book["author"])
    print("Verfügbar:", book["available"])


def borrow_book(book, person):
    book["available"] = False
    book["borrowed_by"] = person


show_book(book)
borrow_book(book, "Mariam")

print()
print("Ausgeliehen an:", book["borrowed_by"])
print("Verfügbar:", book["available"])
