# Movie Night Planner

## Goal

Move functions into your own module. Work directly in `starter.py` and create `movie_tools.py` next to it.

## Task

1. Create `movie_tools.py` next to `starter.py` and write the following functions:
   - `show_movies(movies)` displays each movie's title, genre, and watched status.
   - `find_unwatched(movies)` returns a new list of movies that have yet to be watched.
   - `find_by_genre(movies, genre)` returns a new list of movies in the given genre.
   - `count_watched(movies)` returns the number of movies that have been watched.
2. Import the module at the top of `starter.py`:

```python
import movie_tools
```

3. Call all functions from `starter.py` using `movie_tools.function_name(...)`.
4. Ask for a genre with `input()` and display the filtered movies.
5. Run the program with `python3 starter.py` and follow the expected output.

Keep the movie data in `starter.py`. Do not use `input()` inside the module.

## Expected output

```text
All movies:
- Nordlicht (Drama) - watched: True
- Chaos im Café (Komödie) - watched: False
- Reise zum Mars (Science-Fiction) - watched: False
- Der letzte Bus (Komödie) - watched: True
- Signal aus der Tiefe (Science-Fiction) - watched: False

Not watched yet:
- Chaos im Café (Komödie) - watched: False
- Reise zum Mars (Science-Fiction) - watched: False
- Signal aus der Tiefe (Science-Fiction) - watched: False

Watched movies: 2
Which genre do you want to search for? Komödie

Found:
- Chaos im Café (Komödie) - watched: False
- Der letzte Bus (Komödie) - watched: True
```

## Bonus: Change the data

Choose one or both extensions:

- `mark_watched(movies, title)` finds a movie by its title and sets `watched` to `True`.
- `add_movie(movies, title, genre)` creates a new dictionary and appends it to the list with `watched: False`.

Ask for the required values in `starter.py`.

## Done when

- `starter.py` can be started with `python3 starter.py`
- `movie_tools.py` contains all four main functions
- filter functions return new lists
- your output matches the example
