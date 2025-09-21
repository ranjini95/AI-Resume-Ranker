from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def rank_resumes(resume_texts, jd_text):
    """
    resume_texts: list of strings (text extracted from resumes)
    jd_text: string (job description)
    Returns: list of similarity scores
    """
    all_texts = [jd_text] + resume_texts
    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform(all_texts)
    jd_vector = vectors[0]
    resume_vectors = vectors[1:]
    scores = cosine_similarity(jd_vector, resume_vectors)[0]
    return scores
