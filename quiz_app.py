#quiz_app.py
import random
import time
quiz_questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. New Delhi", "B. Mumbai", "C. Chennai", "D. Kolkata"],
        "answer": "A"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["A. Python", "B. Java", "C. JavaScript", "D. All of the above"],
        "answer": "D"
    },
    {
        "question": "Who developed Python?",
        "options": ["A. Guido van Rossum", "B. Elon Musk", "C. Bill Gates", "D. Dennis Ritchie"],
        "answer": "A"
    },
    {
        "question": "What symbol is used for comments in Python?",
        "options": ["A. //", "B. #", "C. /* */", "D. --"],
        "answer": "B"
    }
]
def run_quiz(questions):
    score = 0
    random.shuffle(questions)

    print("Welcome to the Python Quiz! 🧠")
    print("------------------------------------\n")

    for q in questions:
        print(q["question"])
        for opt in q["options"]:
            print(opt)
        answer = input("Enter your answer (A/B/C/D): ").upper()

        if answer == q["answer"]:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer was {q['answer']}\n")

        time.sleep(1)

    print("------------------------------------")
    print(f"Your final score is {score}/{len(questions)} 🎯")
run_quiz(quiz_questions)
