def generate_feedback(score, ats_score, missing_skills):

    feedback = []

    if score < 50:
        feedback.append("Improve your resume structure.")

    elif score < 70:
        feedback.append("Add more technical projects.")

    elif score < 80:
        feedback.append("Include certifications.")

    if ats_score < 70:
        feedback.append("Improve ATS compatibility by adding relevant keywords.")

    if "sql" in missing_skills:
        feedback.append("Learn SQL and add SQL projects.")

    if "tensorflow" in missing_skills:
        feedback.append("Learn TensorFlow.")

    if "pytorch" in missing_skills:
        feedback.append("Mention PyTorch experience.")

    if "react" in missing_skills:
        feedback.append("Build React projects.")

    if len(feedback) == 0:
        feedback.append("Excellent Resume! Keep it updated.")

    return feedback