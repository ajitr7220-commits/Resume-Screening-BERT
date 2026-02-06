from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def calculate_similarity(resume_embeddings, jd_embedding):
    scores =  cosine_similarity(resume_embeddings, jd_embedding)
    return scores.ravel()
    
