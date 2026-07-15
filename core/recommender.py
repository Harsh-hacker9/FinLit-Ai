import pandas as pd
from sklearn.preprocessing import MultiLabelBinarizer
from utils.config import CURRICULUM_PATH
from typing import List

class LearningRecommender:
    def __init__(self):
        self.curriculum = pd.read_csv(CURRICULUM_PATH)
        # Represent topics by prerequisites (one-hot)
        self.mlb = MultiLabelBinarizer()
        # Fixed parsing: handle float-like strings (e.g., "1.0") and empty cells
        prereq_lists = self.curriculum["prerequisite_ids"].apply(
            lambda x: [int(float(i)) for i in str(x).split(",") if i.strip() != ""]
            if pd.notna(x) else []
        ).tolist()
        self.topic_features = self.mlb.fit_transform(prereq_lists)
        self.topic_ids = self.curriculum["topic_id"].values

    def recommend_next(self, completed_ids: List[int], scores: dict = None) -> List[int]:
        """
        completed_ids: list of topic ids the user has passed.
        scores: optional {topic_id: score} for more nuanced recommendation.
        Returns up to 3 recommended topic ids.
        """
        # User vector = average of completed topics' features
        if not completed_ids:
            # No history -> recommend lowest difficulty topics
            return self.curriculum[self.curriculum["difficulty"] == 1]["topic_id"].tolist()[:3]

        user_vec = self.topic_features[self._ids_to_indices(completed_ids)].mean(axis=0)
        # Candidates: topics not completed and whose prerequisites are all met
        candidates = []
        for idx, row in self.curriculum.iterrows():
            tid = row["topic_id"]
            if tid in completed_ids:
                continue
            prereqs = [int(float(p)) for p in str(row["prerequisite_ids"]).split(",") if p.strip() != ""]
            if all(pr in completed_ids for pr in prereqs):
                # Similarity between user vector and topic vector
                sim = user_vec.dot(self.topic_features[idx].T)
                candidates.append((tid, sim))
        # Sort by similarity descending
        candidates.sort(key=lambda x: x[1], reverse=True)
        return [tid for tid, _ in candidates[:3]]

    def _ids_to_indices(self, topic_ids):
        indices = []
        for tid in topic_ids:
            match = self.curriculum.index[self.curriculum["topic_id"] == tid].tolist()
            if match:
                indices.append(match[0])
        return indices