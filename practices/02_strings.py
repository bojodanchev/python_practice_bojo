# 02_strings.py
# Goal: get comfortable with string methods, slicing, f-strings, and regex.
# Run with: python 02_strings.py

import re

bio = "bojo danchev | sofia | ai automation, rag pipelines, python/fastapi | email: bojo@example.com"

# 1) title case the name (only the name before the first '|')
# expected: 'Bojo Danchev | sofia | ...'
parts = bio.split('|')
parts[0] = parts[0].strip().title()
fixed = ' | '.join(parts)
print(fixed)

# 2) extract the city as a lowercase word without spaces around
city = bio.split('|')[1].strip().capitalize()
print("city:", city)

# 3) turn skills into a list: ['ai automation', 'rag pipelines', 'python/fastapi']
skills_string = bio.split('|')[2].strip()
skills = [skill.strip() for skill in skills_string.split(',')]
print("skills:", skills)

# 4) validate the email with a regex and extract the username part before '@'
email_string = bio.split('|')[-1]
email = email_string.split(':')[-1].strip()
match = re.match(r'(\S+)@', email)
if match:
    username = match.group(1)
print("email user:", username)

# 5) build a clean sentence like:
#    'Bojo lives in Sofia and works on ai automation, rag pipelines, python/fastapi.'
first_name = parts[0].split(' ')[0]
skills_str = ', '.join(skills)
sentence = f"{first_name} lives in {city} and works on {skills_str}."
print(sentence)
