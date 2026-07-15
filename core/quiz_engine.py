import json
import random
from typing import List, Dict
from utils.config import QUIZ_PATH, PASS_THRESHOLD

class QuizEngine:
    def __init__(self):
        with open(QUIZ_PATH, "r", encoding="utf-8") as f:
            self.all_questions = json.load(f)
        self.topics = set(q["topic_id"] for q in self.all_questions)

    def get_questions_by_topic(self, topic_id: int, num_questions: int = 5) -> List[Dict]:
        pool = [q for q in self.all_questions if q["topic_id"] == topic_id]
        return random.sample(pool, min(num_questions, len(pool)))

    def evaluate_answers(self, questions: List[Dict], user_answers: List[int]) -> Dict:
        correct = sum(1 for q, ans in zip(questions, user_answers) if q["correct"] == ans)
        total = len(questions)
        score = correct / total
        passed = score >= PASS_THRESHOLD
        return {
            "correct": correct,
            "total": total,
            "score": score,
            "passed": passed,
            "topic_id": questions[0]["topic_id"]  # assumes homogeneous
        }