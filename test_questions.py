
test_questions = {
    "easy": [
        "What is the total number of credits in the AI and Data Science curriculum?",
        "What is the name of the curriculum document?",
        "Which academic year is mentioned in the curriculum?",
        "What are the main categories of courses in the curriculum?",
        "What is the course code for Introduction to Data Analytics and Visualisation?",
        "How many credits does Introduction to Data Analytics and Visualisation carry?",
        "What are the main objectives of the Data Analytics and Visualisation course?",
        "Which professional electives are available in Artificial Intelligence?",
        "Does the curriculum include professional elective courses?",
        "Which topics are covered in the Data Analytics and Visualisation course?"
    ],

    "hard": [
        "Explain how the curriculum balances foundational courses and specialised AI courses.",
        "How does the curriculum prepare students for careers in Artificial Intelligence and Data Science?",
        "Compare the purpose of Data Analytics and Visualisation with Machine Learning courses.",
        "What skills can students develop through the professional electives in Artificial Intelligence?",
        "Explain how data cleaning, exploratory data analysis and predictive modelling are connected.",
        "Which courses or subjects help students understand data processing and analysis?",
        "How do the available AI electives cover different areas of Artificial Intelligence?",
        "Explain the role of mathematics in preparing students for Machine Learning.",
        "How does the curriculum combine theoretical knowledge with practical learning?",
        "Identify the courses that could help students develop skills in computer vision, NLP and healthcare AI."
    ],

    "unanswerable": [
        "What is the exact placement percentage of students from this university?",
        "What is the annual tuition fee for the AI and Data Science programme?",
        "Which companies visited the campus for placements in 2026?",
        "What is the hostel fee for first-year students?",
        "Who is the current Head of the AI and Data Science Department at Malla Reddy University?"
    ]
}

print("Total easy questions:", len(test_questions["easy"]))
print("Total hard questions:", len(test_questions["hard"]))
print("Total unanswerable questions:", len(test_questions["unanswerable"]))
print("Total questions:", sum(len(q) for q in test_questions.values()))
