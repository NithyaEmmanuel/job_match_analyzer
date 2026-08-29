"""
analyzer.py
------------
The core engine. Three metrics, as promised in your resume bullet:

1. Skill Match %       -> how many JD-required skills appear in the resume
2. Keyword Similarity  -> TF-IDF + cosine similarity between full texts
3. Overall Score       -> weighted blend of the two above (0-100%)

Plus: skill-gap analysis (missing skills) and improvement suggestions.
"""

import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skills_data import get_flat_skill_list


def clean_text(text):
    """Lowercase + remove extra whitespace/special chars for matching."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#./\s]", " ", text)  # keep + # . / for skills like c++, c#, node.js
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_skills(text):
    """
    Scans text for any skill keyword from SKILLS_DB.
    Uses word-boundary matching so 'r' doesn't match inside 'programming'.
    Returns a set of matched skills (lowercase).
    """
    cleaned = clean_text(text)
    found = set()

    for skill in get_flat_skill_list():
        skill_clean = skill.lower()
        # \b works fine for most skills; for multi-word skills we just check substring
        if " " in skill_clean or "." in skill_clean or "+" in skill_clean or "#" in skill_clean:
            if skill_clean in cleaned:
                found.add(skill_clean)
        else:
            pattern = r"\b" + re.escape(skill_clean) + r"\b"
            if re.search(pattern, cleaned):
                found.add(skill_clean)

    return found


def calculate_skill_match(resume_text, jd_text):
    """
    Compares skills required in JD vs skills present in resume.
    Returns: match_percent, matched_skills, missing_skills
    """
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    if not jd_skills:
        return 0.0, set(), set()

    matched = resume_skills.intersection(jd_skills)
    missing = jd_skills.difference(resume_skills)

    match_percent = (len(matched) / len(jd_skills)) * 100
    return round(match_percent, 1), matched, missing


def calculate_keyword_similarity(resume_text, jd_text):
    """
    TF-IDF vectorizes both texts and computes cosine similarity.
    This captures overall textual/contextual overlap, not just
    exact skill keywords — e.g. phrasing, responsibilities, tools mentioned.
    Returns a percentage (0-100).
    """
    if not resume_text.strip() or not jd_text.strip():
        return 0.0

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform([resume_text, jd_text])
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]

    return round(similarity * 100, 1)


def calculate_overall_score(skill_match_pct, keyword_sim_pct,
                              skill_weight=0.6, keyword_weight=0.4):
    """
    Weighted overall compatibility score.
    Skill match is weighted higher (0.6) since recruiters/ATS systems
    care more about exact required skills than general phrasing overlap.
    """
    overall = (skill_match_pct * skill_weight) + (keyword_sim_pct * keyword_weight)
    return round(overall, 1)


def generate_suggestions(missing_skills):
    """
    Turns missing skills into human-readable, actionable suggestions.
    """
    if not missing_skills:
        return ["Great job! Your resume covers all the key skills mentioned in the job description."]

    suggestions = []
    for skill in sorted(missing_skills):
        suggestions.append(
            f"Consider adding '{skill.title()}' to your resume if you have experience with it "
            f"(e.g. in a project, course, or work experience bullet)."
        )
    return suggestions


def analyze(resume_text, jd_text):
    """
    Master function that runs the full analysis pipeline.
    Returns a single dictionary — this is what app.py will consume.
    """
    skill_match_pct, matched_skills, missing_skills = calculate_skill_match(resume_text, jd_text)
    keyword_sim_pct = calculate_keyword_similarity(resume_text, jd_text)
    overall_score = calculate_overall_score(skill_match_pct, keyword_sim_pct)
    suggestions = generate_suggestions(missing_skills)

    return {
        "skill_match_pct": skill_match_pct,
        "keyword_similarity_pct": keyword_sim_pct,
        "overall_score": overall_score,
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "suggestions": suggestions,
    }