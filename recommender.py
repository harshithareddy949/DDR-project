import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def build_model(df):
    tfidf = TfidfVectorizer(stop_words='english', ngram_range=(1,2))
    matrix = tfidf.fit_transform(df['features'])
    return tfidf, matrix


def generate_reason(skill):
    return f"This course is recommended because it matches your interest in {skill}."


def generate_use(subject):
    use_map = {
        "Business": "Learn business strategies and real-world applications",
        "Web Development": "Build real websites and web apps",
        "IT & Software": "Develop technical and coding skills",
        "Personal Development": "Improve productivity and mindset"
    }
    return use_map.get(subject, "Gain valuable industry skills")


def recommend(skill, df, tfidf, matrix, top_n=6):

    skill = skill.lower()

    skill_vec = tfidf.transform([skill])
    sim = cosine_similarity(skill_vec, matrix).flatten()

    df = df.copy()

    df["score"] = (
        sim * 0.7 +
        (df["Rating"]/df["Rating"].max()) * 0.2 +
        (df["num_subscribers"]/df["num_subscribers"].max()) * 0.1
    )

    df = df.sort_values("score", ascending=False)

    df["reason"] = df.apply(lambda x: generate_reason(skill), axis=1)
    df["use"] = df["subject"].apply(generate_use)

    return df.head(top_n)