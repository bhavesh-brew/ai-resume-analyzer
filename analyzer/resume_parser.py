import re

from analyzer.resume_sections import split_resume_sections
from analyzer.utils import remove_duplicates


def parse_resume(text):
    """
    Convert resume text into structured information.
    """

    sections = split_resume_sections(text)

    resume = {

        "name": "",
        "email": "",
        "phone": "",
        "linkedin": "",
        "github": "",

        "education": [],
        "experience": [],
        "projects": [],
        "skills": [],
        "certifications": []

    }

    # -----------------------
    # Name
    # -----------------------

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if line:

            resume["name"] = line

            break

    # -----------------------
    # Email
    # -----------------------

    email = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    if email:

        resume["email"] = email.group()

    # -----------------------
    # Phone
    # -----------------------

    phone = re.search(
        r"(\+91[-\s]?)?[6-9]\d{9}",
        text
    )

    if phone:

        resume["phone"] = phone.group()

    # -----------------------
    # LinkedIn
    # -----------------------

    linkedin = re.search(
        r"https?://(www\.)?linkedin\.com/in/[^\s]+",
        text
    )

    if linkedin:

        resume["linkedin"] = linkedin.group()

    # -----------------------
    # GitHub
    # -----------------------

    github = re.search(
        r"https?://(www\.)?github\.com/[^\s]+",
        text
    )

    if github:

        resume["github"] = github.group()

    # -----------------------
    # Education
    # -----------------------

    resume["education"] = sections.get("Education", [])

    # -----------------------
    # Experience
    # -----------------------

    resume["experience"] = sections.get("Experience", [])

    # -----------------------
    # Projects
    # -----------------------

    resume["projects"] = sections.get("Projects", [])

    # -----------------------
    # Skills
    # -----------------------

    skills = []

    for line in sections.get("Skills", []):

        skills.extend(line.split(","))

    resume["skills"] = remove_duplicates(skills)

    # -----------------------
    # Certifications
    # -----------------------

    certifications = []

    for line in sections.get("Certifications", []):

        certifications.extend(line.split(","))

    resume["certifications"] = remove_duplicates(certifications)

    return resume