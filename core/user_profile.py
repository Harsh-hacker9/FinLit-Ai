from dataclasses import dataclass, field
from typing import Dict, List

@dataclass
class UserProfile:
    completed_topics: List[int] = field(default_factory=list)
    quiz_scores: Dict[int, float] = field(default_factory=dict)  # topic_id -> score
    badges: List[str] = field(default_factory=list)

    def add_completed_topic(self, topic_id: int, score: float):
        if topic_id not in self.completed_topics:
            self.completed_topics.append(topic_id)
        self.quiz_scores[topic_id] = score
        # Badge logic
        if len(self.completed_topics) >= 5 and "Halfway" not in self.badges:
            self.badges.append("Halfway")
        if all(t in self.completed_topics for t in [1,2,3,4]) and "Investor Starter" not in self.badges:
            self.badges.append("Investor Starter")

# Global in-memory store (in production, use DB or session state)
user_db: Dict[str, UserProfile] = {}