# ==========================================
# FULL PYTHON TERMINAL QUIZ GAME
# ==========================================

# 1. The Question Bank 

quiz_data = [
    {
        "question": "Which component is known as the 'brain' of the computer?",
        "options": ["A. RAM", "B. CPU", "C. Hard Drive", "D. GPU"],
        "answer": "B"
    },
    {
        "question": "What does 'IP' stand for in computer networking?",
        "options": ["A. Internal Protocol", "B. Internet Provider", "C. Internet Protocol", "D. Interface Program"],
        "answer": "C"
    },
    {
        "question": "Which data type in Python is used to store a sequence of characters?",
        "options": ["A. Integer", "B. Float", "C. String", "D. Boolean"],
        "answer": "C"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. func", "B. define", "C. function", "D. def"],
        "answer": "D"
    },
    {
        "question": "What is the correct extension for a Python file?",
        "options": ["A. .py", "B. .pt", "C. .pyt", "D. .python"],
        "answer": "A"
    },
    {
        "question": "Which symbol is used to write a single-line comment in Python?",
        "options": ["A. //", "B. #", "C. /*", "D. <!--"],
        "answer": "B"
    },
    {
        "question": "What does RAM stand for?",
        "options": ["A. Read Access Memory", "B. Random Access Memory", "C. Run Applied Memory", "D. Real Audio Module"],
        "answer": "B"
    },
    {
        "question": "Which of the following is an assignment operator in Python?",
        "options": ["A. ==", "B. =", "C. ===", "D. !="],
        "answer": "B"
    },
    {
        "question": "What is the primary language used to structure a webpage?",
        "options": ["A. Python", "B. CSS", "C. HTML", "D. SQL"],
        "answer": "C"
    },
    {
        "question": "Which function is used to get input from the user in Python?",
        "options": ["A. read()", "B. scan()", "C. get()", "D. input()"],
        "answer": "D"
    }
]

# 2. Initialize Score Tracker

score = 0

print("=== Welcome to the Python Quiz Game! ===")
print("Please answer by typing A, B, C, or D.\n")

# 3. The Main Game Loop

for item in quiz_data:
    print(item["question"])
    
    for option in item["options"]:
        print(option)
        
    user_answer = input("Your answer: ").strip().upper()
    
    correct_letter = item["answer"]
    correct_text = ""
    for opt in item["options"]:
        if opt.startswith(correct_letter):
            correct_text = opt.split(". ")[1].upper() 
    

    if user_answer == correct_letter or user_answer == correct_text:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! The correct answer was {correct_letter} ({correct_text}).\n")