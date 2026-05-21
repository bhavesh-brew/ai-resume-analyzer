def calculate_ats_score(text, skills):

    score = 0

    # Skill score
    score += len(skills) * 5

    # Resume length check
    if len(text) > 1000:
        score += 20

    # Important sections
    sections = [
        "education",
        "skills",
        "experience",
        "projects",
        "certifications"
    ]

    for section in sections:

        if section.lower() in text.lower():
            score += 5

    # Limit score to 100
    if score > 100:
        score = 100

    return score