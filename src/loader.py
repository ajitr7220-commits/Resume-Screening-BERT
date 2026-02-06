import pandas as pd
from src.text_cleaner import clean_text

def load_resumes(csv_path):
    df = pd.read_csv(csv_path)
    if "clean_resumes" not in df.columns:
        raise ValueError("column'clean_resumes' not found")
    texts = df["clean_resumes"].dropna().tolist()
    names = [f"Resume_{i}" for i in range(len(texts))]
    return names, texts

        
def load_job_description(path):
    with open(path, "r", encoding="utf-8") as f:
        return clean_text(f.read())        
