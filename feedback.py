def generate_feedback(score, ats_score, missing_skills):

    feedback = []

    if score < 60:
        feedback.append("Your resume needs significant improvement.")

    elif score < 80:
        feedback.append("Your resume is good but can be improved.")

    else:
        feedback.append("Your resume is well structured.")

    if ats_score < 70:
        feedback.append("Improve ATS compatibility by adding more relevant keywords.")

    if len(missing_skills) > 0:
        feedback.append("Add these missing skills:")

        for skill in missing_skills:
            feedback.append(skill)

    feedback.append("Include GitHub and LinkedIn profile links.")
    feedback.append("Mention certifications if available.")
    feedback.append("Add internship or project experience.")

    return feedback