
import streamlit as st

from utils.interviewer import generate_question
from utils.evaluator import evaluate_answer

st.set_page_config(
    page_title="AI Interview Coach",
    layout="wide"
)

st.title("🎯 AI Interview Preparation Coach")

domain = st.selectbox(
    "Select Domain",
    [
        "Python",
        "Machine Learning",
        "Generative AI",
        "Data Structures",
        "HR"
    ]
)

level = st.selectbox(
    "Difficulty",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

if st.button("Generate Question"):

    question = generate_question(domain, level)

    st.session_state["question"] = question

if "question" in st.session_state:

    st.subheader("Question")

    st.write(st.session_state["question"])

    answer = st.text_area(
        "Your Answer"
    )

    if st.button("Evaluate"):

        feedback = evaluate_answer(
            st.session_state["question"],
            answer
        )

        st.subheader("Feedback")

        st.write(feedback)