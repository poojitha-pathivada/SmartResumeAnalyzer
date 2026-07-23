from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(filename, score, ats_score, role, found_skills, missing_skills, feedback):

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("<b>Smart Resume Analyzer Report</b>", styles["Title"]))

    elements.append(Paragraph(f"<b>Resume Score:</b> {score}/100", styles["Normal"]))
    elements.append(Paragraph(f"<b>ATS Score:</b> {ats_score}%", styles["Normal"]))
    elements.append(Paragraph(f"<b>Target Role:</b> {role}", styles["Normal"]))

    elements.append(Paragraph("<br/><b>Matched Skills</b>", styles["Heading2"]))
    if found_skills:
        for skill in found_skills:
            elements.append(Paragraph(f"• {skill}", styles["Normal"]))
    else:
        elements.append(Paragraph("No matched skills.", styles["Normal"]))

    elements.append(Paragraph("<br/><b>Missing Skills</b>", styles["Heading2"]))
    if missing_skills:
        for skill in missing_skills:
            elements.append(Paragraph(f"• {skill}", styles["Normal"]))
    else:
        elements.append(Paragraph("No missing skills.", styles["Normal"]))

    elements.append(Paragraph("<br/><b>Suggestions</b>", styles["Heading2"]))
    if feedback:
        for item in feedback:
            elements.append(Paragraph(f"• {item}", styles["Normal"]))
    else:
        elements.append(Paragraph("No suggestions.", styles["Normal"]))

    doc.build(elements)