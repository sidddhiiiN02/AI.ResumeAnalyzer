import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9 ]', ' ', text)
    return text


def extract_words(text):
    words = text.split()
    stopwords = [
        "the","and","is","in","to","of","a","with","for","on",
        "at","by","an","be","this","that"
    ]
    return [w for w in words if w not in stopwords and len(w) > 2]


def match_resume(resume_text, job_desc):

    import re
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    # Clean text
    def clean_text(text):
        text = text.lower()
        text = re.sub(r'[^a-zA-Z0-9 ]', ' ', text)
        return text

    def extract_words(text):
        words = text.split()
        stopwords = ["the","and","is","in","to","of","a","with","for","on"]
        return [w for w in words if w not in stopwords and len(w) > 2]

    resume_text = clean_text(resume_text)
    job_desc = clean_text(job_desc)

    # TF-IDF similarity
    vectorizer = TfidfVectorizer(stop_words='english')
    vectors = vectorizer.fit_transform([resume_text, job_desc])
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0] * 100

    # Extract words
    resume_words = extract_words(resume_text)
    job_words = extract_words(job_desc)

    # 🔥 FIXED MATCHING (NO SETS)
    matched = []
    missing = []

    for word in job_words:
        if word in resume_words:
            matched.append(word)
        else:
            missing.append(word)

    # Score
    if len(job_words) > 0:
        skill_score = (len(matched) / len(job_words)) * 100
    else:
        skill_score = 0

    final_score = (0.7 * skill_score) + (0.3 * similarity)

    return round(final_score, 2), matched, job_words, missing