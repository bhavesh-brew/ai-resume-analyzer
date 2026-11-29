def generate_questions(resume):

    skills = [s.lower() for s in resume.get("skills", [])]

    questions = []

    if "python" in skills:
        questions.append("Explain Python decorators.")
        questions.append("What are Python generators?")

    if "flask" in skills:
        questions.append("Explain Flask routing.")
        questions.append("Difference between GET and POST requests.")

    if "machine learning" in skills:
        questions.append("Explain supervised learning.")
        questions.append("Difference between bias and variance.")
        questions.append("What is overfitting?")
        questions.append("Explain cross validation.")

    if "nlp" in skills:
        questions.append("Explain Named Entity Recognition.")
        questions.append("How does tokenization work?")

    questions.extend([
        "Tell me about yourself.",
        "Describe your best project.",
        "Why should we hire you?",
        "What are your strengths?",
        "Where do you see yourself in five years?"
    ])

    return questions