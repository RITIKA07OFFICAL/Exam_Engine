import streamlit as st
from database import load_questions, save_result
from exam_engine import evaluate_exam

st.title("Online Examination Evaluation Engine")

questions = load_questions()

student_name = st.text_input("Enter Student Name")

answers = {}

for q_id, q_data in questions.items():

    st.subheader(f"Question {q_id}")
    st.write(q_data["question"])

    option = st.radio(
        "Select Answer",
        q_data["options"],
        key=q_id
    )

    answers[q_id] = option[0]

if st.button("Submit Exam"):

    result = evaluate_exam(questions, answers)

    result_data = {
        "name": student_name,
        "score": result["score"],
        "total": result["total"],
        "percentage": result["percentage"],
        "result": result["result"]
    }

    save_result(result_data)

    st.success("Exam Evaluated!")

    st.write("Score:", result["score"])
    st.write("Total Questions:", result["total"])
    st.write("Percentage:", result["percentage"])
    st.write("Result:", result["result"])