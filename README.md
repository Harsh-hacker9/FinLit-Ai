# 📘 FinLit AI – Educational Financial Literacy Platform

An **AI-powered interactive tutor** that teaches personal finance through a smart FAQ chatbot, adaptive quizzes, and a savings simulator.  
Built with Python, Streamlit, and modern NLP (Sentence Transformers).

[![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red?logo=streamlit)](https://streamlit.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🚀 Features

- **💬 Smart FAQ Chatbot** – Ask questions in natural language; it finds the best matching answer using semantic search (Sentence Transformers).
- **📚 Adaptive Learning Path** – Recommends the next topic based on your quiz results and completed lessons.
- **📝 Interactive Quizzes** – Test your knowledge; pass a topic to unlock more advanced modules.
- **💰 Savings Simulator** – Project your savings with adjustable monthly contributions, interest rates, and inflation (interactive Plotly charts).
- **🏅 Gamification** – Earn badges as you master financial concepts.
- **⚙️ No‑code Customization** – All educational content is managed in simple JSON/CSV files.

---

## 🧠 AI/ML Explained

| Feature | Technique |
|--------|-----------|
| **FAQ Search** | Semantic similarity with `all-MiniLM-L6-v2` (384‑dimensional embeddings). Understands synonyms and paraphrased questions. |
| **Learning Recommender** | Content‑based filtering using prerequisite one‑hot encoding & cosine similarity. |
| **User Profiling** | Quiz scoring + threshold classification; tracks completed topics to infer proficiency. |
| **Forecasting** | Mathematical future‑value‑of‑annuity formulas (ready to be upgraded to LSTM/Prophet). |

---

## 🛠️ Tech Stack

- **Framework:** Streamlit (UI + backend)
- **NLP:** `sentence-transformers`
- **Machine Learning:** `scikit-learn`
- **Data Processing:** `pandas`, `numpy`
- **Visualization:** `plotly`
- **Storage:** JSON / CSV files

---

## 📋 System Requirements

- **Python 3.8 or higher** (3.10+ recommended)
- **pip** (latest version)
- **Git** (optional, for cloning)
- **Operating System:** Windows, macOS, or Linux

---

## 📥 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/finlit-ai.git
cd finlit-ai
If you don't use Git, download the ZIP from GitHub and extract it.

2. Create a Virtual Environment (strongly recommended)
Windows (PowerShell)

powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
If you see “running scripts is disabled”, run this first:

powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
macOS / Linux

bash
python3 -m venv .venv
source .venv/bin/activate
After activation, your terminal prompt should show (.venv).

3. Install Dependencies
bash
pip install --upgrade pip
pip install -r requirements.txt
requirements.txt content (for reference):

text
streamlit>=1.28
sentence-transformers>=2.2
scikit-learn>=1.3
pandas>=2.0
numpy>=1.24
plotly>=5.14
4. Verify Installation
Run this inside the virtual environment:

bash
python -c "import streamlit; print(streamlit.__version__)"
If it prints a version number without errors, everything is ready.

▶️ Run the Application
Make sure the virtual environment is active, then:

bash
streamlit run app.py
Or, if the streamlit command is not found:

bash
python -m streamlit run app.py
The app will open automatically in your browser at http://localhost:8501.

📂 Project Structure
text
finlit-ai/
├── app.py                     # Main application entry point
├── core/
│   ├── __init__.py            # (empty)
│   ├── faq_engine.py          # Semantic FAQ search engine
│   ├── recommender.py         # Learning path recommender
│   ├── forecaster.py          # Savings projection logic
│   ├── quiz_engine.py         # Quiz management and evaluation
│   └── user_profile.py        # In‑memory user state
├── data/
│   ├── faq.json               # FAQ knowledge base (Q&A)
│   ├── curriculum.csv         # Topics, difficulty, prerequisites
│   └── quiz.json              # Multiple‑choice questions
├── utils/
│   ├── __init__.py            # (empty)
│   └── config.py              # Paths, model name, thresholds
├── requirements.txt
└── README.md
✏️ Customizing the Content
You can modify all educational material without writing any Python code.

📄 data/faq.json
Format:

json
[
  {
    "question": "What is compound interest?",
    "answer": "Compound interest is the interest...",
    "topic": "Compound Interest"
  },
  ...
]
question: the question users may ask.

answer: the educational response.

topic: a short topic label (displayed in the UI).

⚠️ Important: The file must be valid JSON. No trailing comma after the last object. Use a JSON validator if you run into errors.

📊 data/curriculum.csv
Columns: topic_id, topic_name, difficulty, prerequisite_ids

Example:

csv
topic_id,topic_name,difficulty,prerequisite_ids
1,Budgeting Basics,1,
2,Compound Interest,2,1
3,Saving Strategies,2,1
4,Introduction to Investing,3,2
prerequisite_ids: comma‑separated list of topic IDs that must be completed first. Leave empty for beginner topics.

Use whole numbers only (1,2,3… not 1.0).

📝 data/quiz.json
Format:

json
[
  {
    "topic_id": 1,
    "question": "What does the 50/30/20 rule suggest for savings?",
    "options": ["50%", "30%", "20%", "10%"],
    "correct": 2
  },
  ...
]
correct is the index of the right answer (starting from 0).

All questions for the same topic_id will be grouped; at least 5 per topic recommended.

🔧 Troubleshooting
1. streamlit: command not found
Ensure you activated the virtual environment.

Use python -m streamlit run app.py instead.

2. ImportError: DEFAULT_EXCLUDED_CONTENT_TYPES from starlette
This is a version conflict. Reinstall Streamlit in a fresh virtual environment (as described above).

If you must use the global environment: pip install "starlette<0.34".

3. json.decoder.JSONDecodeError when loading FAQ or quiz
Your faq.json or quiz.json has a syntax error (missing comma, extra comma, etc.).

Paste your JSON into jsonlint.com to find the mistake.

Verify the file is saved with UTF-8 encoding.

4. ValueError: invalid literal for int() with base 10: '1.0'
In curriculum.csv, the prerequisite_ids column contains float strings like 1.0.

Fix: Replace 1.0 with 1 in the CSV file, or use the updated recommender.py (which handles floats).

The latest version of core/recommender.py already includes the safe int(float(i)) conversion.

5. App loads but FAQ search returns no results
Check that faq.json is not empty and contains at least 3-4 entries.

The semantic threshold is 0.3; very short or off‑topic questions might not match. Try rephrasing.

☁️ Deploy to Streamlit Cloud (Free)
Push your code to a public GitHub repository (include all files).

Visit share.streamlit.io and sign in with GitHub.

Click "New app" and select:

Repository: your-username/finlit-ai

Branch: main

Main file path: app.py

Click Deploy. Your app will be live in minutes and automatically updated on every push.

🤝 Contributing
Pull requests are welcome! If you want to add features, improve the FAQ, or fix bugs:

Fork the repository

Create a new branch (git checkout -b feature/amazing-feature)

Make your changes and commit (git commit -m 'Add amazing feature')

Push to the branch (git push origin feature/amazing-feature)

Open a Pull Request

📄 License
This project is licensed under the MIT License – see the LICENSE file for details.

🙏 Acknowledgements
Streamlit for making Python web apps simple.

Sentence Transformers for state‑of‑the‑art semantic search.

The open‑source community for making AI accessible to everyone.

Built with ❤️ to spread financial literacy.
Happy learning!
