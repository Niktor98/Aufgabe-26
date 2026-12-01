def show_movies(movies):
    for movie in movies:
        print("-", movie["title"], f'({movie["genre"]}) - gesehen: {movie["watched"]}')


def find_unwatched(movies):
    result = []
    for movie in movies:
        if not movie["watched"]:
            result.append(movie)
    return result


def find_by_genre(movies, genre):
    result = []
    for movie in movies:
        if movie["genre"] == genre:
            result.append(movie)
    return result


def count_watched(movies):
    count = 0
    for movie in movies:
        if movie["watched"]:
            count += 1
    return count
