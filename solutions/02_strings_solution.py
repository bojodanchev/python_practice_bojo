# solutions/02_strings_solution.py
import re

bio = "bojo danchev | sofia | ai automation, rag pipelines, python/fastapi | email: bojo@example.com"

name, city_part, skills_part, email_part = [x.strip() for x in bio.split("|")]
fixed_name = name.title()
fixed = " | ".join([fixed_name, city_part, skills_part, email_part])
print(fixed)

city = city_part.lower()
print("city:", city)

skills = [s.strip() for s in skills_part.split(",")]
print("skills:", skills)

m = re.search(r"email:\s*([^@\s]+)@([^\s]+)", email_part, re.I)
username = m.group(1) if m else ""
print("email user:", username)

sentence = f"{fixed_name.split()[0]} lives in {city_part.strip().title()} and works on {skills_part.strip()}."
print(sentence)
