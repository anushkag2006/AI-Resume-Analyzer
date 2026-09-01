import difflib

def get_similarity_score(text1, text2):
    # This calculates a basic ratio of similarity between 0 and 1
    return difflib.SequenceMatcher(None, text1, text2).ratio()

def generate_feedback(resume_text, jd_text, resume_skills, jd_skills):
    # JD skills can be extracted similarly
    missing = set(jd_skills) - set(resume_skills)
    score = get_similarity_score(resume_text, jd_text) * 100  # scale to 0-100
    
    feedback = {
        "match_score": round(score, 2),
        "matched_skills": list(set(resume_skills) & set(jd_skills)),
        "missing_skills": list(missing),
        "suggestions": []
    }
    if missing:
        feedback["suggestions"].append(f"Consider adding these skills: {', '.join(missing)}")
    if score < 60:
        feedback["suggestions"].append("Your resume may not be sufficiently aligned; rephrase your experience to reflect the job requirements.")
    # Add more logic (e.g., check if years of experience mentioned, etc.)
    return feedback