from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List

class EmbeddingService:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        # This will download the model (~80MB) on first initialization
        self.model = SentenceTransformer(model_name)

    def get_embedding(self, text: str) -> List[float]:
        """
        Generates a 384-dimensional vector for the given text.
        """
        embedding = self.model.encode(text)
        return embedding.tolist()

    def get_cosine_similarity(self, v1: List[float], v2: List[float]) -> float:
        """
        Calculates the similarity between two vectors.
        """
        vec1 = np.array(v1)
        vec2 = np.array(v2)
        return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))
