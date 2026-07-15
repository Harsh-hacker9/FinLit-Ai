import streamlit as st
import plotly.express as px
from core.faq_engine import FAQEngine
from core.recommender import LearningRecommender
from core.forecaster import project_savings
from core.quiz_engine import QuizEngine
from core.user_profile import UserProfile, user_db
from utils.config import CURRICULUM_PATH
import pandas as pd

# Page config
st.set_page_config(page_title="FinLit AI", page_icon="💰", layout="wide")

# Initialize engines (cached)
@st.cache_resource
def load_engines():
    faq = FAQEngine()
    rec = LearningRecommender()
    quiz = QuizEngine()
    curriculum = pd.read_csv(CURRICULUM_PATH)
    return faq, rec, quiz, curriculum

faq_engine, recommender, quiz_engine, curriculum_df = load_engines()

# User handling
if "user_id" not in st.session_state:
    st.session_state.user_id = "demo_user"
user_id = st.session_state.user_id
if user_id not in user_db:
    user_db[user_id] = UserProfile()
profile = user_db[user_id]

# Sidebar navigation
menu = st.sidebar.radio("Navigate", ["🏠 Home", "💬 Ask a Question", "📚 Learning Path", "💰 Savings Simulator", "📊 My Progress"])

# Home
if menu == "🏠 Home":
    st.title("📘 Financial Literacy AI Tutor")
    st.markdown("""
    **Welcome!** Boost your money skills with AI-powered lessons, a smart FAQ,
    personalised learning paths, and interactive savings simulators.
    """)
    if profile.badges:
        st.subheader("🏅 Your Badges")
        st.write(", ".join(profile.badges))
    else:
        st.info("Complete topics to earn badges!")

# FAQ Chatbot
elif menu == "💬 Ask a Question":
    st.title("💬 Smart FAQ")
    query = st.text_input("Ask a financial question:")
    if query:
        with st.spinner("Searching knowledge base..."):
            results = faq_engine.search(query)
        if results:
            for i, res in enumerate(results):
                with st.expander(f"**{res['question']}** (Score: {res['score']:.2f})"):
                    st.write(res["answer"])
                    st.caption(f"Topic: {res['topic']}")
        else:
            st.warning("No good match found. Try rephrasing or ask about budgeting/saving/investing.")

# Learning Path
elif menu == "📚 Learning Path":
    st.title("📚 Your Learning Path")
    # Show recommended topics
    rec_topics = recommender.recommend_next(profile.completed_topics, profile.quiz_scores)
    st.subheader("Recommended Next Topics")
    if rec_topics:
        for tid in rec_topics:
            topic = curriculum_df[curriculum_df["topic_id"] == tid].iloc[0]
            st.markdown(f"**{topic['topic_name']}** (Difficulty: {'⭐'*topic['difficulty']})")
    else:
        st.success("All available topics completed! You're a financial ninja!")

    # Quiz section
    st.subheader("Test Your Knowledge")
    topic_options = curriculum_df[~curriculum_df["topic_id"].isin(profile.completed_topics)]
    if topic_options.empty:
        st.write("You have completed all topics!")
    else:
        selected_topic = st.selectbox("Choose a topic to quiz:", topic_options["topic_name"].tolist())
        topic_id = topic_options[topic_options["topic_name"] == selected_topic]["topic_id"].values[0]
        questions = quiz_engine.get_questions_by_topic(topic_id)
        if not questions:
            st.warning("No questions available for this topic.")
        else:
            user_answers = []
            for i, q in enumerate(questions):
                ans = st.radio(f"Q{i+1}. {q['question']}", q["options"], key=f"q_{topic_id}_{i}")
                user_answers.append(q["options"].index(ans))
            if st.button("Submit Answers"):
                result = quiz_engine.evaluate_answers(questions, user_answers)
                st.write(f"Score: {result['score']*100:.0f}% ({result['correct']}/{result['total']})")
                if result["passed"]:
                    st.success("Congratulations! Topic mastered.")
                    profile.add_completed_topic(topic_id, result["score"])
                    st.balloons()
                else:
                    st.error("Keep studying and try again.")

# Savings Simulator
elif menu == "💰 Savings Simulator":
    st.title("💰 Savings & Investment Simulator")
    col1, col2 = st.columns(2)
    with col1:
        monthly = st.number_input("Monthly savings (₹)", min_value=100, value=5000, step=500)
        years = st.slider("Investment horizon (years)", 1, 40, 10)
        rate = st.slider("Annual return (%)", 0.0, 20.0, 7.0) / 100
    with col2:
        inflation = st.slider("Inflation rate (%)", 0.0, 10.0, 3.0) / 100

    df, summary = project_savings(monthly, years, rate, inflation)
    st.subheader("Projected Wealth Over Time")
    fig = px.line(df, x="Year", y=["Nominal Balance", "Real Balance (today's money)"],
                  title="Savings Growth", labels={"value": "Balance (₹)", "variable": "Type"})
    st.plotly_chart(fig, use_container_width=True)

    st.metric("Total nominal corpus", f"₹ {summary['total_nominal']:,.2f}")
    st.metric("Inflation‑adjusted corpus", f"₹ {summary['total_real']:,.2f}")

# Progress Dashboard
elif menu == "📊 My Progress":
    st.title("📊 My Learning Progress")
    completed = profile.completed_topics
    all_topics = curriculum_df["topic_id"].tolist()
    progress = len(completed) / len(all_topics) if all_topics else 0
    st.progress(progress, text=f"{progress*100:.0f}% topics completed")

    st.subheader("Completed Topics")
    if completed:
        comp_df = curriculum_df[curriculum_df["topic_id"].isin(completed)][["topic_name", "difficulty"]]
        st.dataframe(comp_df)
    else:
        st.info("Start quizzing to complete topics.")