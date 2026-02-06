def rank_resumes(resume_names, scores, top_k=5):
    ranked = list(zip(resume_names, scores))
    ranked.sort(key=lambda x: x[1], reverse=True)
    return ranked[:top_k]
