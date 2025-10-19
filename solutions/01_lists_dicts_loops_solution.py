# solutions/01_lists_dicts_loops_solution.py

movies = [
    {"id": 1, "title": "The Matrix", "year": 1999, "rating": 8.7, "genres": ["Action", "Sci-Fi"]},
    {"id": 2, "title": "Interstellar", "year": 2014, "rating": 8.6, "genres": ["Adventure", "Drama", "Sci-Fi"]},
    {"id": 3, "title": "Inception", "year": 2010, "rating": 8.8, "genres": ["Action", "Adventure", "Sci-Fi"]},
    {"id": 4, "title": "Parasite", "year": 2019, "rating": 8.6, "genres": ["Drama", "Thriller"]},
    {"id": 5, "title": "Coco", "year": 2017, "rating": 8.4, "genres": ["Animation", "Family", "Fantasy"]},
]

after_2010 = [m["title"] for m in movies if m["year"] >= 2010]
print("after_2010:", after_2010)

avg_rating = sum(m["rating"] for m in movies) / len(movies)
print("avg_rating:", round(avg_rating, 2))

genre_counts = {}
for m in movies:
    for g in m["genres"]:
        genre_counts[g] = genre_counts.get(g, 0) + 1
print("genre_counts:", genre_counts)

best = None
for m in movies:
    if best is None:
        best = m
    elif (m["rating"] > best["rating"]) or (m["rating"] == best["rating"] and m["year"] > best["year"]):
        best = m
print("best:", best)

summary = [{"title": m["title"], "is_old": m["year"] < 2015, "rounded_rating": round(m["rating"], 1)} for m in movies]
print("summary:", summary)
