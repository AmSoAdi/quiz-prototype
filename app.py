import streamlit as st

st.title("AI Quiz Prototype (Hackathon Demo)")

# Teacher Input
st.header("Teacher Input")
topic = st.text_input("Enter Topic (e.g., Physics Motion)")
num_qs = st.slider("Number of Questions", 1, 5, 3)

# Sample questions (hardcoded for demo)
sample_quiz = [
    {
        "question": "Who proposed the three laws of motion?",
        "options": ["Albert Einstein", "Isaac Newton", "Galileo Galilei", "Nikola Tesla"],
        "answer": "Isaac Newton"
    },
    {
        "question": "What is the SI unit of force?",
        "options": ["Newton", "Joule", "Watt", "Pascal"],
        "answer": "Newton"
    },
    {
        "question": "Explain Newton’s First Law of Motion in 1-2 sentences.",
        "type": "descriptive",
        "keywords": ["inertia", "rest", "motion"]
    }
]

# Quiz State
if "submitted" not in st.session_state:
    st.session_state.submitted = False
if "score" not in st.session_state:
    st.session_state.score = 0

# Student Quiz
st.header("Student Quiz Attempt")
answers = {}

for i, q in enumerate(sample_quiz):
    st.subheader(f"Q{i+1}: {q['question']}")
    if q.get("type") == "descriptive":
        answers[i] = st.text_area("Your Answer", key=f"q{i}")
    else:
        answers[i] = st.radio("Choose one:", q["options"], key=f"q{i}")

# Submit & Evaluate
if st.button("Submit Quiz"):
    score = 0
    for i, q in enumerate(sample_quiz):
        if q.get("type") == "descriptive":
            ans = answers[i].lower()
            if any(kw in ans for kw in q["keywords"]):
                score += 1
        else:
            if answers[i] == q["answer"]:
                score += 1

    st.session_state.submitted = True
    st.session_state.score = score

# Show Results
if st.session_state.submitted:
    st.success(f"Your Score: {st.session_state.score}/{len(sample_quiz)}")
    st.write("Leaderboard (Demo)")
    st.write("1. Student A – 3/3")
    st.write("2. You –", f"{st.session_state.score}/{len(sample_quiz)}")
    st.write("3. Student B – 1/3")
