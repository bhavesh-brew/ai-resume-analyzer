def recommend_career(resume):

    skills = [s.lower() for s in resume.get("skills", [])]

    recommendations = {}

    # Default values
    recommendations["Best Role"] = "Software Engineer"

    recommendations["Other Roles"] = [
        "Backend Developer",
        "Python Developer"
    ]

    recommendations["Salary"] = "₹4–8 LPA"

    recommendations["Next Skills"] = [
        "Docker",
        "GitHub Actions",
        "SQL"
    ]

    recommendations["Certifications"] = [
        "Google AI Essentials"
    ]

    recommendations["Roadmap"] = [
        "Programming",
        "Projects",
        "Internship",
        "Placement"
    ]

    if "machine learning" in skills or "python" in skills:

        recommendations["Best Role"] = "AI Engineer"

        recommendations["Other Roles"] = [
            "Machine Learning Engineer",
            "Data Scientist",
            "Python Developer"
        ]

        recommendations["Salary"] = "₹6–10 LPA"

        recommendations["Next Skills"] = [
            "TensorFlow",
            "PyTorch",
            "Docker",
            "Kubernetes",
            "FastAPI"
        ]

        recommendations["Certifications"] = [
            "Google AI Essentials",
            "AWS Machine Learning Specialty",
            "Microsoft Azure AI Engineer"
        ]

        recommendations["Roadmap"] = [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "Computer Vision",
            "MLOps",
            "Cloud Deployment"
        ]

    return recommendations