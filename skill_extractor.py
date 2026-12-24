import re

SKILLS = [
    "Python", "Java", "C++", "JavaScript",
    "HTML", "CSS", "React", "Node.js",
    "SQL", "MySQL", "MongoDB",
    "Machine Learning", "Deep Learning",
    "TensorFlow", "Pandas", "NumPy",
    "Power BI", "Tableau", "Excel",
    "AWS", "Azure", "Git", "GitHub",
    "Docker", "Kubernetes", "REST APIs",
    "Django", "Flask", "Data Analysis",
    "Communication", "Problem Solving"
]

def extract_skills(text):
    found = []

    for skill in SKILLS:
        pattern = (
            r"(?<!\w)" + re.escape(skill)
            + r"(?!\w)"
        )

        if re.search(pattern, text, re.IGNORECASE):
            found.append(skill)

    return found