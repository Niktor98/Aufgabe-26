import movie_tools

movies = [
    {"title": "Nordlicht", "genre": "Drama", "watched": True},
    {"title": "Chaos im Café", "genre": "Komödie", "watched": False},
    {"title": "Reise zum Mars", "genre": "Science-Fiction", "watched": False},
    {"title": "Der letzte Bus", "genre": "Komödie", "watched": True},
    {"title": "Signal aus der Tiefe", "genre": "Science-Fiction", "watched": False},
]

print("Alle Filme:")
movie_tools.show_movies(movies)

print()
print("Noch nicht gesehen:")
unwatched_movies = movie_tools.find_unwatched(movies)
movie_tools.show_movies(unwatched_movies)

print()
print("Gesehene Filme:", movie_tools.count_watched(movies))

genre = input("Nach welchem Genre möchtest du suchen? ")

print()
print("Gefunden:")
genre_movies = movie_tools.find_by_genre(movies, genre)
movie_tools.show_movies(genre_movies)