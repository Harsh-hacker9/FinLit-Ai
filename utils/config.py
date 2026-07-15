import os
from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

# FAQ
FAQ_PATH = DATA_DIR / "faq.json"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"   # 384-dim, fast
TOP_K_FAQ = 3

# Curriculum
CURRICULUM_PATH = DATA_DIR / "curriculum.csv"

# Quiz
QUIZ_PATH = DATA_DIR / "quiz.json"
PASS_THRESHOLD = 0.7

# Forecaster
DEFAULT_RETURN_RATE = 0.07
INFLATION_RATE = 0.03