# solutions/03_io_json_csv_solution.py
import json, csv, os
from statistics import mean

BASE = os.path.dirname(__file__)
DATA = os.path.join(os.path.dirname(BASE), "data")

with open(os.path.join(DATA, "users.json"), "r", encoding="utf-8") as f:
    users = json.load(f)["users"]

bg_users = sorted([u["name"] for u in users if u.get("country") == "BG"])
print("BG users:", bg_users)

ratings = []
year_counts = {}

with open(os.path.join(DATA, "movies.csv"), newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    movies = list(reader)
    for row in movies:
        year = int(row["year"])
        year_counts[year] = year_counts.get(year, 0) + 1
        genres = row["genres"].split("|")
        rating = float(row["rating"])
        if "Animation" in genres:
            ratings.append(rating)

avg_anim = mean(ratings) if ratings else 0.0
top_year = max(year_counts, key=year_counts.get) if year_counts else None

print("avg Animation rating:", round(avg_anim, 2))
print("top_year:", top_year)

# write top_movies.csv
outp = os.path.join(DATA, "top_movies.csv")
written = 0
with open(outp, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["title", "year", "rating"])
    writer.writeheader()
    for row in movies:
        if float(row["rating"]) >= 8.6:
            writer.writerow({
                "title": row["title"],
                "year": row["year"],
                "rating": row["rating"],
            })
            written += 1
print("top_movies rows:", written)
