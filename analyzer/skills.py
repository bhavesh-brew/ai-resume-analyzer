import re

SKILLS_DB = [
    "python",
    "java",
    "c",
    "c++",
    "javascript",
    "react",
    "react native",
    "flask",
    "django",
    "machine learning",
    "deep learning",
    "sql",
    "mongodb",
    "html",
    "css",
    "typescript",
    "redux",
    "graphql",
    "git",
    "agile",
    "scrum"
]

def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in SKILLS_DB:

        pattern = r'\b' + re.escape(skill.lower()) + r'\b'

        if re.search(pattern, text):

            found_skills.append(skill)

    return found_skills