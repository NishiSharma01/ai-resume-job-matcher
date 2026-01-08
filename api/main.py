from fastapi import FastAPI
from pydantic import BaseModel
from functools import lru_cache


from src.preprocessing.text_cleaner import clean_text
from src.extraction.skill_extractor import load_skill_taxonomy, extract_skills
from src.scoring.matcher import final_match_score
from sentence_transformers import SentenceTransformer
import time

print("⏳ Loading embedding model...")
start = time.time()

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

print(f"✅ Model loaded in {round(time.time() - start, 2)} seconds")
_ = embedding_model.encode("warmup")
print("🔥 Model warm-up completed")


app = FastAPI(title="AI Resume Job Matcher API")
@app.get("/health")
def health():
    return {"status": "ok"}
taxonomy = load_skill_taxonomy("data/skills_taxonomy.json")


class MatchRequest(BaseModel):
    resume_text: str
    job_description: str


@app.post("/match")
def match_resume(request: MatchRequest):
    resume_clean = clean_text(request.resume_text)
    jd_clean = clean_text(request.job_description)

    resume_skills = extract_skills(resume_clean, taxonomy)
    jd_skills = extract_skills(jd_clean, taxonomy)

    matched_skills = {}

    for category in resume_skills:
        resume_set = set(resume_skills.get(category, []))
        jd_set = set(jd_skills.get(category, []))

        overlap = resume_set.intersection(jd_set)

        if overlap:
            matched_skills[category] = list(overlap)


    result = final_match_score(
        resume_clean,
        jd_clean,
        resume_skills,
        jd_skills
    )

    return {
        **result,
        "resume_skills": resume_skills,
        "job_skills": jd_skills,
        "matched_skills": matched_skills
    }
