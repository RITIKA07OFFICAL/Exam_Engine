def evaluate_exam(questions, student_answers):

    score = 0
    total = len(questions)

    for q_id, q_data in questions.items():

        correct = q_data["answer"]
        student = student_answers.get(q_id)

        if student == correct:
            score += 1

    percentage = (score / total) * 100

    if percentage >= 50:
        result = "PASS"
    else:
        result = "FAIL"

    summary = {
        "score": score,
        "total": total,
        "percentage": percentage,
        "result": result
    }

    return summary