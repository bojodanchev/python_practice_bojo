# solutions/04_api_parse_compute_solution.py
import json, sys
try:
    import requests
except Exception:
    requests = None

SAMPLE = {
    "todos": [
        {"userId": 1, "id": 1, "title": "study python", "completed": True},
        {"userId": 1, "id": 2, "title": "write code", "completed": False},
        {"userId": 2, "id": 3, "title": "ship MVP", "completed": True},
        {"userId": 2, "id": 4, "title": "fix bugs", "completed": False},
        {"userId": 1, "id": 5, "title": "train", "completed": True},
    ]
}

def fetch_todos():
    url = "https://jsonplaceholder.typicode.com/todos"
    if requests is None:
        return SAMPLE["todos"]
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        print("Falling back to SAMPLE due to:", e, file=sys.stderr)
        return SAMPLE["todos"]

todos = fetch_todos()

# 1) completion rate for userId 1
u1 = [t for t in todos if t.get("userId") == 1]
completion_rate = sum(1 for t in u1 if t.get("completed")) / len(u1) if u1 else 0.0
print("user 1 completion rate:", round(completion_rate, 3))

# 2) userId -> incomplete titles
incomplete_titles = {}
for t in todos:
    if not t.get("completed"):
        uid = t.get("userId")
        incomplete_titles.setdefault(uid, []).append(t.get("title", ""))
print("incomplete titles:", incomplete_titles)

# 3) top 3 longest titles
top3 = sorted([t.get("title","") for t in todos], key=len, reverse=True)[:3]
print("top3 longest titles:", top3)
