def calculate_completeness(resume):

    fields = {
        "Name": resume.get("name"),
        "Email": resume.get("email"),
        "Phone": resume.get("phone"),
        "LinkedIn": resume.get("linkedin"),
        "GitHub": resume.get("github"),
        "Education": resume.get("education"),
        "Experience": resume.get("experience"),
        "Projects": resume.get("projects"),
        "Skills": resume.get("skills"),
        "Certifications": resume.get("certifications")
    }

    completed = 0

    for value in fields.values():

        if value:

            completed += 1

    percentage = int((completed / len(fields)) * 100)

    return percentage, fields