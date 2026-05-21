import re

def extract_job_skills(job_description):

    skills = []

    skill_keywords = [
        "python",
        "java",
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

    job_description = job_description.lower()

    for skill in skill_keywords:

        pattern = r'\b' + re.escape(skill) + r'\b'

        if re.search(pattern, job_description):

            skills.append(skill)

    return skills


def calculate_match(resume_skills, job_skills):

    matched = []

    missing = []

    for skill in job_skills:

        if skill in resume_skills:
            matched.append(skill)

        else:
            missing.append(skill)

    if len(job_skills) == 0:
        score = 0

    else:
        score = int((len(matched) / len(job_skills)) * 100)

    return score, missing