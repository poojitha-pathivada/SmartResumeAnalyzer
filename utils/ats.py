def check_ats(text, role):

    text = text.lower()

    skills = {

        "AI Engineer": [
            "python", "machine learning", "deep learning",
            "tensorflow", "pytorch", "numpy",
            "pandas", "sql", "flask", "git", "docker"
        ],

        "Machine Learning Engineer": [
            "python", "machine learning", "tensorflow",
            "pytorch", "scikit-learn", "numpy",
            "pandas", "sql", "git"
        ],

        "Data Scientist": [
            "python", "machine learning", "statistics",
            "numpy", "pandas", "matplotlib",
            "seaborn", "scikit-learn", "sql"
        ],

        "Data Analyst": [
            "python", "sql", "excel",
            "power bi", "tableau", "statistics",
            "pandas", "numpy"
        ],

        "Software Engineer": [
            "python", "java", "c++",
            "git", "oop", "data structures",
            "algorithms", "sql"
        ],

        "Full Stack Developer": [
            "html", "css", "javascript",
            "react", "node", "express",
            "mongodb", "mysql", "git"
        ],

        "Web Developer": [
            "html", "css", "javascript",
            "react", "node", "express",
            "mongodb", "mysql", "bootstrap", "git"
        ],

        "Cloud Engineer": [
            "aws", "azure", "docker",
            "kubernetes", "linux",
            "terraform", "jenkins"
        ]
    }

    required_skills = skills.get(role, [])

    found = []
    missing = []

    for skill in required_skills:
        if skill in text:
            found.append(skill)
        else:
            missing.append(skill)

    if len(required_skills) == 0:
        ats_score = 0
    else:
        ats_score = int((len(found) / len(required_skills)) * 100)

    return ats_score, found, missing