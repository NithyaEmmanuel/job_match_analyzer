"""
skills_data.py
----------------
A simple keyword database of tech + soft skills, grouped by category.
This is what the analyzer searches for inside resume/JD text.

Feel free to extend these lists — that's literally how you improve
the accuracy of this project later (mention it as a "future work" point
in your resume bullet / README).
"""

SKILLS_DB = {
    "Programming Languages": [
        "python", "java", "c++", "c#", "javascript", "typescript", "sql",
        "r", "go", "golang", "rust", "kotlin", "swift", "php", "scala", "matlab"
    ],
    "Web / Frameworks": [
        "react", "angular", "vue", "django", "flask", "streamlit", "fastapi",
        "node.js", "nodejs", "express", "spring", "spring boot", "next.js",
        "html", "css", "bootstrap", "tailwind"
    ],
    "Data / ML": [
        "machine learning", "deep learning", "nlp", "natural language processing",
        "pandas", "numpy", "scikit-learn", "sklearn", "tensorflow", "pytorch",
        "keras", "opencv", "data analysis", "data visualization", "matplotlib",
        "seaborn", "power bi", "tableau", "statistics"
    ],
    "Databases": [
        "mysql", "postgresql", "mongodb", "sqlite", "oracle", "redis",
        "firebase", "dynamodb", "cassandra"
    ],
    "Cloud / DevOps": [
        "aws", "azure", "gcp", "google cloud", "docker", "kubernetes",
        "jenkins", "ci/cd", "git", "github", "gitlab", "terraform", "linux"
    ],
    "Tools / Other": [
        "excel", "jira", "postman", "figma", "rest api", "restful api",
        "graphql", "agile", "scrum", "unit testing", "api development"
    ],
    "Soft Skills": [
        "communication", "leadership", "teamwork", "problem solving",
        "critical thinking", "time management", "collaboration",
        "adaptability", "project management"
    ],
}


def get_flat_skill_list():
    """Returns a single flat list of every skill keyword across categories."""
    flat = []
    for skills in SKILLS_DB.values():
        flat.extend(skills)
    return flat