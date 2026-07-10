score = 0

questions = [
    {
        "question": "1. What is the capital of Pakistan?",
        "options": ["A. Karachi", "B. Lahore", "C. Islamabad", "D. Peshawar"],
        "answer": "c"
    },
    {
        "question": "2. Which planet is known as the Red Planet?",
        "options": ["A. Earth", "B. Mars", "C. Venus", "D. Jupiter"],
        "answer": "b"
    },
    {
        "question": "3. Who developed Python?",
        "options": ["A. James Gosling", "B. Dennis Ritchie", "C. Guido van Rossum", "D. Bjarne Stroustrup"],
        "answer": "c"
    },
    {
        "question": "4. Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. define", "C. def", "D. fun"],
        "answer": "c"
    },
    {
        "question": "5. What is 15 + 25?",
        "options": ["A. 30", "B. 35", "C. 40", "D. 45"],
        "answer": "c"
    },
    {
        "question": "6. Which data type stores True or False?",
        "options": ["A. Integer", "B. Boolean", "C. String", "D. Float"],
        "answer": "b"
    },
    {
        "question": "7. Which symbol is used for comments in Python?",
        "options": ["A. //", "B. <!-- -->", "C. #", "D. **"],
        "answer": "c"
    },
    {
        "question": "8. Which loop repeats until a condition becomes false?",
        "options": ["A. if", "B. while", "C. switch", "D. break"],
        "answer": "b"
    },
    {
        "question": "9. Which operator checks equality?",
        "options": ["A. =", "B. ==", "C. !=", "D. >"],
        "answer": "b"
    },
    {
        "question": "10. What does CPU stand for?",
        "options": [
            "A. Central Processing Unit",
            "B. Computer Processing Unit",
            "C. Central Program Unit",
            "D. Control Processing Unit"
        ],
        "answer": "a"
    }
]

print("=" * 45)
print("     GENERAL KNOWLEDGE QUIZ")
print("=" * 45)

name = input("Enter your name: ")

for q in questions:
    print("\n" + q["question"])
    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").strip().lower()

    if user_answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
        print("Correct Answer:", q["answer"].upper())

percentage = (score / len(questions)) * 100

print("\n" + "=" * 45)
print("Quiz Completed")
print("=" * 45)
print("Student :", name)
print("Score   :", score, "/", len(questions))
print("Percent :", percentage, "%")

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "Fail"

print("Grade   :", grade)

if grade == "Fail":
    print("Better luck next time!")
else:
    print("Congratulations!")