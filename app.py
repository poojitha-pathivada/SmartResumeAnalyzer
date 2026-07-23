from flask import Flask, render_template, request, send_file
import os
import sqlite3

from utils.feedback import generate_feedback
from utils.ats import check_ats
from utils.parser import extract_text
from utils.scorer import calculate_score
from pdf_report import generate_pdf

app = Flask(__name__)
latest_result = {}
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    global latest_result

    resume = request.files["resume"]

    if resume.filename == "":
        return "No file selected"

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], resume.filename)
    resume.save(filepath)

    # Extract text
    text = extract_text(filepath)

    # Selected role
    role = request.form["role"]

    # ATS Analysis
    ats_score, found_skills, missing_skills = check_ats(text, role)

    # Resume Score
    score = calculate_score(text)

    # Smart Feedback
    feedback = generate_feedback(score, ats_score, missing_skills)

    # Store latest result for PDF
    latest_result = {
        "score": score,
        "ats_score": ats_score,
        "role": role,
        "found_skills": found_skills,
        "missing_skills": missing_skills,
        "feedback": feedback
    }

    # Save to database
    conn = sqlite3.connect("resume.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO analysis(filename, resume_score, ats_score, role)
        VALUES (?, ?, ?, ?)
    """, (resume.filename, score, ats_score, role))

    conn.commit()
    conn.close()

    return render_template(
        "result.html",
        score=score,
        text=text,
        ats_score=ats_score,
        found_skills=found_skills,
        missing_skills=missing_skills,
        feedback=feedback,
        role=role
    )


@app.route("/history")
def history():

    search = request.args.get("search", "")

    conn = sqlite3.connect("resume.db")
    cursor = conn.cursor()

    if search:
        cursor.execute(
            "SELECT * FROM analysis WHERE filename LIKE ?",
            ("%" + search + "%",)
        )
    else:
        cursor.execute("SELECT * FROM analysis")

    rows = cursor.fetchall()

    conn.close()

    return render_template(
        "history.html",
        rows=rows,
        search=search
    )
@app.route("/clear_history")
def clear_history():

    conn = sqlite3.connect("resume.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM analysis")

    conn.commit()
    conn.close()

    return render_template(
        "history.html",
        rows=[],
        search=""
    )

    return render_template(
        "history.html",
        rows=rows,
        search=search
    )

@app.route("/download")
def download():

    if not latest_result:
        return "Please analyze a resume first."

    generate_pdf(
        "Resume_Report.pdf",
        latest_result["score"],
        latest_result["ats_score"],
        latest_result["role"],
        latest_result["found_skills"],
        latest_result["missing_skills"],
        latest_result["feedback"]
    )

    return send_file("Resume_Report.pdf", as_attachment=True)
    


if __name__ == "__main__":
    app.run(debug=True)