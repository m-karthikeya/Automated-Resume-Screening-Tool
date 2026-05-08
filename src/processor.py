#processor

import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def clean_text(text):
    """Standard cleaning for NLP processing."""
    text = text.lower()
    text = re.sub(r'http\S+\s*', ' ', text)
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def get_score_interpretation(score):
    """
    Calibrated thresholds for TF-IDF similarity.
    30%+ represents a very high skill overlap in vector space.
    """
    if score >= 30: 
        return "High: Strong Match"
    elif score >= 15: 
        return "Medium: Potential Match"
    else: 
        return "Low: Not Relevant"

def analyze_skills(jd_text, resume_text):
    """Identifies matched and missing skills."""
    skill_bank = [
        "python", "java", "sql", "aws", "azure", "docker", "kubernetes", 
        "pandas", "numpy", "react", "node", "agile", "machine learning", 
        "tableau", "excel", "git", "api", "rest", "nosql", "mongodb"
    ]
    
    jd_lower = jd_text.lower()
    resume_lower = resume_text.lower()
    
    matched = []
    missing = []
    
    for skill in skill_bank:
        if skill in jd_lower:
            if skill in resume_lower:
                matched.append(skill.title())
            else:
                missing.append(skill.title())
                
    return ", ".join(matched), ", ".join(missing)

def calculate_similarity(job_description, resume_text):
    """Calculates Match Score using TF-IDF."""
    cleaned_jd = clean_text(job_description)
    cleaned_resume = clean_text(resume_text)
    
    vectorizer = TfidfVectorizer(stop_words='english')
    try:
        tfidf_matrix = vectorizer.fit_transform([cleaned_jd, cleaned_resume])
        return cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    except:
        return 0.0