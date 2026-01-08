from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from functools import lru_cache

# Load once (expensive operation)
model = SentenceTransformer("all-MiniLM-L6-v2")

@lru_cache(maxsize=512)
def get_embedding(text:str):
    #convet text into vector embedding
    print("🔁 Computing embedding")
    return model.encode([text])

def semantic_similarity(text1:str,text2:str)->float:
    #compute semantic similarity between two sentence
    emb1=get_embedding(text1)
    emb2=get_embedding(text2)
    score=cosine_similarity(emb1,emb2)[0][0]
    return round(float(score),3)

def skill_match_score(resume_skills: dict, jd_skills: dict) -> float:
    """
    Compute skill match score based on overlap between resume and JD skills.
    """
    resume_set = set()
    jd_set = set()

    for skills in resume_skills.values():
        resume_set.update(skills)

    for skills in jd_skills.values():
        jd_set.update(skills)

    if not jd_set:
        return 0.0

    matched = resume_set.intersection(jd_set)
    score = len(matched) / len(jd_set)

    return round(score, 3)

def final_match_score(
    resume_text: str,
    jd_text: str,
    resume_skills: dict,
    jd_skills: dict,
    skill_weight: float = 0.5,
    semantic_weight: float = 0.5
) -> dict:
    """
    Compute final job match score with explainability.
    """
    skill_score = skill_match_score(resume_skills, jd_skills)
    semantic_score = semantic_similarity(resume_text, jd_text)

    final_score = (
        skill_weight * skill_score +
        semantic_weight * semantic_score
    )

    return {
        "final_score": round(final_score * 100, 2),
        "skill_match_score": round(skill_score * 100, 2),
        "semantic_similarity_score": round(semantic_score * 100, 2)
    }


if __name__ == "__main__":
    from src.preprocessing.text_cleaner import clean_text
    from src.extraction.skill_extractor import load_skill_taxonomy, extract_skills

    resume = "Python developer with experience in Machine Learning, NLP and Docker"
    jd = "Looking for an ML engineer skilled in Python, NLP and cloud tools"

    resume_clean = clean_text(resume)
    jd_clean = clean_text(jd)

    taxonomy = load_skill_taxonomy("data/skills_taxonomy.json")

    resume_skills = extract_skills(resume_clean, taxonomy)
    jd_skills = extract_skills(jd_clean, taxonomy)

    result = final_match_score(
        resume_clean,
        jd_clean,
        resume_skills,
        jd_skills
    )

    print(result)

