import logging
from sentence_transformers import SentenceTransformer, util
import torch

logger = logging.getLogger(__name__)

# Load model globally so it's only loaded once when the app starts
try:
    logger.info("Loading SentenceTransformer model...")
    # 'all-MiniLM-L6-v2' is a fast and effective model for semantic similarity
    model = SentenceTransformer('all-MiniLM-L6-v2')
    logger.info("Model loaded successfully.")
except Exception as e:
    logger.error(f"Failed to load SentenceTransformer model: {e}")
    model = None

def calculate_match_scores(resume_text: str, jobs: list) -> list:
    """
    Takes a resume string and a list of Job objects.
    Returns a list of dictionaries with job details and their match score.
    """
    if not model:
        # Fallback if model fails to load
        logger.warning("Model not loaded, returning 0 scores.")
        return [{"job": job, "match_score": 0.0} for job in jobs]

    if not jobs:
        return []

    # Extract requirements from jobs
    job_requirements = [job.requirements for job in jobs]

    # Compute embeddings
    try:
        resume_embedding = model.encode(resume_text, convert_to_tensor=True)
        job_embeddings = model.encode(job_requirements, convert_to_tensor=True)

        # Compute cosine-similarities
        cosine_scores = util.cos_sim(resume_embedding, job_embeddings)[0]

        results = []
        for i, job in enumerate(jobs):
            # score is a tensor, extract the float value and convert to percentage
            score = cosine_scores[i].item() * 100
            # Ensure score is between 0 and 100
            score = max(0.0, min(100.0, score))
            results.append({
                "job": job,
                "match_score": round(score, 1)
            })
        
        # Sort results by match_score descending
        results = sorted(results, key=lambda x: x["match_score"], reverse=True)
        return results

    except Exception as e:
        logger.error(f"Error calculating match scores: {e}")
        return [{"job": job, "match_score": 0.0} for job in jobs]
