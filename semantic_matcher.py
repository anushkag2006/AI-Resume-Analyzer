from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def get_similarity_score(resume_text, jd_text):
    emb1 = model.encode(resume_text, convert_to_tensor=True)
    emb2 = model.encode(jd_text, convert_to_tensor=True)
    cosine_score = util.pytorch_cos_sim(emb1, emb2)
    return cosine_score.item()

# --- Add this test block ---
if __name__ == "__main__":
    resume = "I am a Python developer with experience in machine learning."
    job_desc = "Looking for a data scientist with Python and ML skills."
    score = get_similarity_score(resume, job_desc)
    print(f"Similarity Score: {score:.4f}")