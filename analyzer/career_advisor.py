"""
Career Advisor Module
"""


def calculate_career_score(resume_data, ats_score):
    """
    Calculate Career Readiness Score.
    """

    score = ats_score

    # -------------------------
    # Education
    # -------------------------

    if resume_data["education"]:
        score += 10

    # -------------------------
    # Experience
    # -------------------------

    if resume_data["experience"]:
        score += 15

    # -------------------------
    # Projects
    # -------------------------

    project_count = len(resume_data["projects"])

    if project_count >= 3:
        score += 15

    elif project_count >= 1:
        score += 10

    # -------------------------
    # Skills
    # -------------------------

    skill_count = len(resume_data["skills"])

    if skill_count >= 10:
        score += 20

    elif skill_count >= 5:
        score += 15

    elif skill_count >= 3:
        score += 10

    # -------------------------
    # Certifications
    # -------------------------

    certification_count = len(resume_data["certifications"])

    if certification_count >= 3:
        score += 10

    elif certification_count >= 1:
        score += 5

    # -------------------------
    # Final Score
    # -------------------------

    score = min(score, 100)

    return score