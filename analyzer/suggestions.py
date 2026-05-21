def generate_suggestions(
    ats_score,
    missing_skills,
    text
):

    suggestions = []

    # ATS score suggestions
    if ats_score < 70:

        suggestions.append(
            "Improve ATS score by adding more relevant skills."
        )

    # Missing skills suggestions
    for skill in missing_skills:

        suggestions.append(
            f"Consider adding skill: {skill}"
        )

    # Resume length suggestion
    if len(text) < 1000:

        suggestions.append(
            "Resume content is short. Add more project details and achievements."
        )

    # Important sections
    important_sections = [
        "projects",
        "experience",
        "education",
        "skills"
    ]

    for section in important_sections:

        if section.lower() not in text.lower():

            suggestions.append(
                f"Add '{section}' section to improve resume quality."
            )

    return suggestions