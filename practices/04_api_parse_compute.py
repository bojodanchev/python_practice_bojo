# 04_api_parse_compute.py
# Goal: call an API, parse JSON, compute a result.
# Run with: python 04_api_parse_compute.py
# If you are offline, this script falls back to a local sample response.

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
    # We'll use JSONPlaceholder if available; otherwise return SAMPLE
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

# TASKS:
# 1) compute completion_rate = completed / total for userId == 1
user1_todos = [t for t in todos if t.get("userId") == 1]
if user1_todos:
    completed_count = sum(1 for t in user1_todos if t.get("completed"))
    completion_rate = completed_count / len(user1_todos)
else:
    completion_rate = 0.0
print("user 1 completion rate:", round(completion_rate, 3))

# 2) build a dict: userId -> list of titles of incomplete todos
incomplete_titles = {}
for todo in todos:
    if not todo.get("completed"):
        user_id = todo.get("userId")
        title = todo.get("title")
        incomplete_titles.setdefault(user_id, []).append(title)
print("incomplete titles:", incomplete_titles)

# 3) find the top 3 longest titles across all todos (by length), return as a list of strings
sorted_todos = sorted(todos, key=lambda t: len(t.get('title', '')), reverse=True)
top3 = [t['title'] for t in sorted_todos[:3]]
print("top3 longest titles:", top3)
