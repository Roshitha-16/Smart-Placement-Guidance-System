from skill_extractor import extract_skills

def match_resume(resume, job_description):
    resume_skills = set(extract_skills(resume))
    job_skills = set(extract_skills(job_description))

    matched = resume_skills & job_skills
    missing = job_skills - resume_skills

    score = None

    if job_skills:
        score = round(
            len(matched) / len(job_skills) * 100,
            2
        )

    return {
        "score": score,
        "matched": sorted(matched),
        "missing": sorted(missing),
        "resume_skills": sorted(resume_skills)
    }