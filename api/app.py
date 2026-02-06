from fastapi import FastAPI
from pydantic import BaseModel
from src.loader import load_resumes, load_job_description
from src.embedder import embed_texts
from src.similarity import calculate_similarity
from src.ranker import rank_resumes

CSV_PATH = "data/processed/resumes_clean.csv"

app = FastAPI(title="Resume Screening API")

#Load resumes ONCE at startup
resume_names, resume_texts = load_resumes(CSV_PATH)
resume_embeddings = embed_texts(resume_texts)

class JDRequest(BaseModel):
    job_description: str
    top_k: int = 5

@app.post("/rank-resumes")
def rank_resumes_api(request: JDRequest):
    jd_text = request.job_description
    jd_embedding = embed_texts([jd_text])

    scores = calculate_similarity(resume_embeddings,jd_embedding)
    results = rank_resumes(resume_names, scores, request.top_k)

    return{"results":[{"resume": name, "score": round(float(score), 3)}for name, score in results]}
