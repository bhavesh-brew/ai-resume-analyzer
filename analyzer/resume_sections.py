"""
Resume Section Extractor
"""

from analyzer.constants import SECTION_HEADERS


def split_resume_sections(text):
    """
    Split resume into logical sections.
    """

    sections = {}

    current_section = "General"

    sections[current_section] = []

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if not line:
            continue

        matched = False

        for header in SECTION_HEADERS:

            if line.lower() == header.lower():

                current_section = header

                sections[current_section] = []

                matched = True

                break

        if not matched:

            sections[current_section].append(line)

    return sections