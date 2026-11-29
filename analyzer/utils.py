import re


def clean_text(text):
    """
    Clean extracted resume text.
    """

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def remove_duplicates(items):
    """
    Remove duplicate items while preserving order.
    """

    seen = set()

    result = []

    for item in items:

        item = item.strip()

        if item and item.lower() not in seen:

            seen.add(item.lower())

            result.append(item)

    return result