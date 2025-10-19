# 01_lists_dicts_loops.py
# Goal: warm up with lists, dictionaries, and loops.
# Run with: python 01_lists_dicts_loops.py

movies = [
    {"id": 1, "title": "The Matrix", "year": 1999, "rating": 8.7, "genres": ["Action", "Sci-Fi"]},
    {"id": 2, "title": "Interstellar", "year": 2014, "rating": 8.6, "genres": ["Adventure", "Drama", "Sci-Fi"]},
    {"id": 3, "title": "Inception", "year": 2010, "rating": 8.8, "genres": ["Action", "Adventure", "Sci-Fi"]},
    {"id": 4, "title": "Parasite", "year": 2019, "rating": 8.6, "genres": ["Drama", "Thriller"]},
    {"id": 5, "title": "Coco", "year": 2017, "rating": 8.4, "genres": ["Animation", "Family", "Fantasy"]},
]

# 1) build a list of titles released after 2010 inclusive
#    expected: ['Interstellar', 'Parasite', 'Coco']
after_2010 = []
for movie in movies:
    if movie['year'] >= 2010:
        after_2010.append(movie['title'])
print("after_2010:", after_2010)

# 2) compute the average rating of all movies
total_rating = 0
for movie in movies:
    total_rating += movie['rating']
avg_rating = total_rating / len(movies)
print("avg_rating:", round(avg_rating, 2))

# 3) build a dictionary: genre -> count across all movies
#    expected example includes: Action:2, Drama:2, Sci-Fi:3, etc.
genre_counts = {}
for movie in movies:
    for genre in movie['genres']:
        genre_counts[genre] = genre_counts.get(genre, 0) + 1
print("genre_counts:", genre_counts)

# 4) find the best movie (highest rating). If a tie, pick the newest year.
best = None
for movie in movies:
    if best is None or movie['rating'] > best['rating'] or (movie['rating'] == best['rating'] and movie['year'] > best['year']):
        best = movie
print("best:", best)

# 5) create a new list of dicts with fields: title, is_old (year < 2015), rounded_rating (1 decimal)
#    expected first item sample: {'title': 'The Matrix', 'is_old': True, 'rounded_rating': 8.7}
summary = [
    {
        "title": movie["title"],
        "is_old": movie["year"] < 2015,
        "rounded_rating": round(movie["rating"], 1),
    }
    for movie in movies
]
print("summary:", summary)
