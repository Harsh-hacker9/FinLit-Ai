from sentence_transformers import SentenceTransformer
import numpy as np
import json
from utils.config import FAQ_PATH, EMBEDDING_MODEL, TOP_K_FAQ

class FAQEngine:
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL)
        with open(FAQ_PATH, "r", encoding="utf-8") as f:
            self.faqs = json.load(f)
        self.questions = [faq["question"] for faq in self.faqs]
        self.question_embeddings = self.model.encode(self.questions, convert_to_numpy=True)

    def search(self, user_query: str) -> list[dict]:
        query_emb = self.model.encode([user_query], convert_to_numpy=True)
        similarities = np.dot(self.question_embeddings, query_emb.T).flatten()
        top_indices = np.argsort(similarities)[-TOP_K_FAQ:][::-1]
        results = []
        for idx in top_indices:
            if similarities[idx] > 0.3:   # confidence threshold
                results.append({
                    "question": self.faqs[idx]["question"],
                    "answer": self.faqs[idx]["answer"],
                    "topic": self.faqs[idx]["topic"],
                    "score": float(similarities[idx])
                })
        return results