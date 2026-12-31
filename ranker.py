from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def rank(job, names, texts):
    """Return (name, score) pairs, best match first."""
    matrix = TfidfVectorizer(stop_words="english").fit_transform([job] + texts)
    scores = cosine_similarity(matrix[0:1], matrix[1:]).ravel()
    results = [(n, round(float(s) * 100, 1)) for n, s in zip(names, scores)]
    return sorted(results, key=lambda r: r[1], reverse=True)
