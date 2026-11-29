def calculate_strength(resume, ats_score):

    strength = {}

    # Skills
    skills = len(resume.get("skills", []))
    strength["Technical Skills"] = min(10, max(1, skills))

    # Projects
    projects = len(resume.get("projects", []))
    strength["Projects"] = min(10, max(1, projects * 4))

    # Experience
    experience = len(resume.get("experience", []))
    strength["Experience"] = min(10, max(1, experience * 5))

    # Education
    education = len(resume.get("education", []))
    strength["Education"] = min(10, max(1, education * 8))

    # ATS
    strength["ATS Compatibility"] = round(ats_score / 10)

    return strength