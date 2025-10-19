# 03_io_json_csv.py
# Goal: read JSON and CSV, then do simple analysis.
# Run with: python 03_io_json_csv.py

import json, csv, os
from statistics import mean

BASE = os.path.dirname(__file__)
DATA = os.path.join(os.path.dirname(BASE), "data")

# 1) read users.json and print all Bulgarian users' names sorted alphabetically
with open(os.path.join(DATA, "users.json"), "r", encoding="utf-8") as f:
    users = json.load(f)["users"]

bg_users = sorted([user['name'] for user in users if user['country'] == 'BG'])
print("BG users:", bg_users)

# 2) read movies.csv and compute:
#   - average rating of Animation movies
#   - the year with the most movies in the dataset (mode by year)
ratings = []
year_counts = {}

with open(os.path.join(DATA, "movies.csv"), newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if "Animation" in row["genres"]:
            ratings.append(float(row["rating"]))
        year = row["year"]
        year_counts[year] = year_counts.get(year, 0) + 1

avg_anim = mean(ratings) if ratings else 0.0
top_year = max(year_counts, key=year_counts.get) if year_counts else None

print("avg Animation rating:", round(avg_anim, 2))
print("top_year:", top_year)

# 3) write a new CSV 'top_movies.csv' with movies rating >= 8.6 keeping: title,year,rating
#    Then print how many rows were written.
top_movies = []
with open(os.path.join(DATA, "movies.csv"), newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if float(row["rating"]) >= 8.6:
            top_movies.append({
                "title": row["title"],
                "year": row["year"],
                "rating": row["rating"],
            })

output_path = os.path.join(BASE, "top_movies.csv")
with open(output_path, "w", newline="", encoding="utf-8") as f:
    if top_movies:
        writer = csv.DictWriter(f, fieldnames=top_movies[0].keys())
        writer.writeheader()
        writer.writerows(top_movies)

written = len(top_movies)
print("top_movies rows:", written)
