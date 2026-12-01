book = {
    "title": "Tschick",
    "author": "Wolfgang Herrndorf",
    "available": True,
}

def show_book(book):
    book["available"] = False
    return book


show_book(book)

print(book["available"])