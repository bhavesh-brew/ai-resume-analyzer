from flask import Flask, render_template, request, send_file
import os

from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

from analyzer.interview import generate_questions
from analyzer.career_recommender import recommend_career
from analyzer.strength import calculate_strength
from analyzer.completeness import calculate_completeness
from analyzer.career_advisor import calculate_career_score
from analyzer.resume_sections import split_resume_sections
from analyzer.nlp_parser import extract_entities
from analyzer.pdf_parser import extract_text_from_pdf
from analyzer.resume_parser import parse_resume
from analyzer.skills import extract_skills
from analyzer.ats import calculate_ats_score
from analyzer.matcher import extract_job_skills, calculate_match
from analyzer.suggestions import generate_suggestions

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
REPORT_FOLDER = "reports"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)

# -----------------------------
# Global Report Data
# -----------------------------

latest_report = {}


@app.route("/", methods=["GET", "POST"])
def home():

    global latest_report

    extracted_text = ""
    extracted_skills = []

    ats_score = 0
    career_score = 0
    match_score = 0
    completeness = 0

    strength = {}
    fields = {}

    interview_questions = []
    career_recommendation = {}

    missing_skills = []
    suggestions = []

    resume_data = {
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

    if request.method == "POST":

        file = request.files["resume"]
        job_description = request.form["job_description"]

        if file:

            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                file.filename
            )

            file.save(filepath)

            extracted_text = extract_text_from_pdf(filepath)

            resume_data = parse_resume(extracted_text)

            entities = extract_entities(extracted_text)

            print("\n========== NLP Entities ==========")
            print(entities)

            sections = split_resume_sections(extracted_text)

            print("\n========== Resume Sections ==========")

            for key, value in sections.items():

                print(f"\n[{key}]")

                for line in value:
                    print(line)

            extracted_skills = extract_skills(extracted_text)

            ats_score = calculate_ats_score(
                extracted_text,
                extracted_skills
            )

            job_skills = extract_job_skills(job_description)

            match_score, missing_skills = calculate_match(
                extracted_skills,
                job_skills
            )

            suggestions = generate_suggestions(
                ats_score,
                missing_skills,
                extracted_text
            )

            career_score = calculate_career_score(
                resume_data,
                ats_score
            )

            career_recommendation = recommend_career(
                resume_data
            )

            interview_questions = generate_questions(
                resume_data
            )

            strength = calculate_strength(
                resume_data,
                ats_score
            )

            completeness, fields = calculate_completeness(
                resume_data
            )

            print("\n========== Resume Strength ==========")
            print(strength)

            print("\n========== Resume Completeness ==========")
            print(completeness)

            print("\n========== Career Score ==========")
            print(career_score)

            latest_report = {
                "resume": resume_data,
                "ats": ats_score,
                "career": career_score,
                "match": match_score,
                "complete": completeness,
                "strength": strength,
                "missing": missing_skills,
                "suggestions": suggestions,
                "career_rec": career_recommendation,
                "questions": interview_questions,
                "skills": extracted_skills
            }

    return render_template(
        "index.html",

        resume=resume_data,
        text=extracted_text,
        skills=extracted_skills,

        ats_score=ats_score,
        career_score=career_score,
        match_score=match_score,
        completeness=completeness,

        strength=strength,
        fields=fields,

        career_recommendation=career_recommendation,
        interview_questions=interview_questions,

        missing_skills=missing_skills,
        suggestions=suggestions
    )


@app.route("/download-report")
def download_report():

    global latest_report

    pdf_path = os.path.join(
        REPORT_FOLDER,
        "AI_Career_Report.pdf"
    )

    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(pdf_path)

    story = []

    story.append(
        Paragraph("<b>AI Career Assistant Report</b>",
                  styles["Title"])
    )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    resume = latest_report.get("resume", {})

    story.append(
        Paragraph("<b>Candidate Information</b>",
                  styles["Heading2"])
    )

    story.append(
        Paragraph(f"Name : {resume.get('name','')}",
                  styles["Normal"])
    )

    story.append(
        Paragraph(f"Email : {resume.get('email','')}",
                  styles["Normal"])
    )

    story.append(
        Paragraph(f"Phone : {resume.get('phone','')}",
                  styles["Normal"])
    )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph("<b>Resume Scores</b>",
                  styles["Heading2"])
    )

    story.append(
        Paragraph(f"ATS Score : {latest_report.get('ats',0)}%",
                  styles["Normal"])
    )

    story.append(
        Paragraph(f"Career Score : {latest_report.get('career',0)}%",
                  styles["Normal"])
    )

    story.append(
        Paragraph(f"Job Match : {latest_report.get('match',0)}%",
                  styles["Normal"])
    )

    story.append(
        Paragraph(f"Completeness : {latest_report.get('complete',0)}%",
                  styles["Normal"])
    )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph("<b>Resume Strength</b>",
                  styles["Heading2"])
    )

    for key, value in latest_report.get("strength", {}).items():

        story.append(
            Paragraph(f"{key} : {value}/10",
                      styles["Normal"])
        )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph("<b>Missing Skills</b>",
                  styles["Heading2"])
    )

    for skill in latest_report.get("missing", []):

        story.append(
            Paragraph("• " + skill,
                      styles["Normal"])
        )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph("<b>AI Suggestions</b>",
                  styles["Heading2"])
    )

    for suggestion in latest_report.get("suggestions", []):

        story.append(
            Paragraph("• " + suggestion,
                      styles["Normal"])
        )

    career = latest_report.get("career_rec", {})

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph("<b>Career Recommendation</b>",
                  styles["Heading2"])
    )

    story.append(
        Paragraph(
            f"Best Role : {career.get('Best Role','')}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Salary : {career.get('Salary','')}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph("<b>Interview Questions</b>",
                  styles["Heading2"])
    )

    for q in latest_report.get("questions", []):

        story.append(
            Paragraph("• " + q,
                      styles["Normal"])
        )

    doc.build(story)

    return send_file(
        pdf_path,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=True)