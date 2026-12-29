
def extract_skills(resume_text):

    skills_list = [
        "Python",
        "Java",
        "C",
        "C++",
        "SQL",
        "Machine Learning",
        "Deep Learning",
        "Artificial Intelligence",
        "Pandas",
        "NumPy",
        "Flask",
        "Django",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "TensorFlow",
        "Scikit-learn",
        "Git",
        "Data Structures"
    ]

    extracted_skills = []

    resume_text = resume_text.lower()

    for skill in skills_list:

        if skill.lower() in resume_text:
            extracted_skills.append(skill)

    return extracted_skills


def compare_skills(resume_skills, job_skills):

    matched_skills = []

    missing_skills = []

    for skill in job_skills:

        if skill in resume_skills:
            matched_skills.append(skill)

        else:
            missing_skills.append(skill)

    if len(job_skills) > 0:
        match_percentage = (
            len(matched_skills) / len(job_skills)
        ) * 100

    else:
        match_percentage = 0

    return matched_skills, missing_skills, match_percentage
