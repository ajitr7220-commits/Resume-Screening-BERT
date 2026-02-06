# Resume Screening API (Sentence-BERT)

This project ranks resumes against a given Job Description using
Sentence-BERT embeddings and cosine similarity.  
It exposes the functionality via a FastAPI REST API.

---

## 🚀 Features
- Resume–Job matching using semantic similarity
- Sentence-BERT embeddings
- FastAPI backend with Swagger UI
- CSV-based resume processing (scalable)
- Clean and modular code structure

---

## 🧠 Tech Stack
- Python
- Sentence-Transformers
- Scikit-learn
- FastAPI
- Pandas
- NumPy

---

## 📁 Project Structure

resume_screening/
│
├── api/
│ └── app.py
│
├── src/
│ ├── loader.py
│ ├── text_cleaner.py
│ ├── embedder.py
│ ├── similarity.py
│ ├── ranker.py
│
├── data/
│ └── processed/
│ └── resumes_clean.csv
│
├── requirements.txt
├── README.md
└── .gitignore


---

## ▶️ How to Run

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt

uvicorn api.app:app --reload

http://127.0.0.1:8000/docs

{
  "job_description": "Looking for a Python developer with NLP and machine learning experience",
  "top_k": 5
}

{
  "results": [
    { "resume": "Resume_12", "score": 0.83 },
    { "resume": "Resume_4", "score": 0.79 }
  ]
}

## Future Improvements

FAISS for large-scale resume search

Docker support

Skill-level weighting

Resume chunking

Author
AjitRout

