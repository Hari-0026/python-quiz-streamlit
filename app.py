
import streamlit as st

st.set_page_config(
    page_title="Python Quiz Application",
    page_icon="🧠",
    layout="centered"
    
)
st.markdown(":small[Deployed by -Hari.]")

# Interface design

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(at top left, rgba(0, 120, 255, 0.13), transparent 45%),
        radial-gradient(at bottom right, rgba(0, 180, 120, 0.10), transparent 45%),
        #080d18;
    color: white;
}

h1, h2, h3, p, label {
    color: #f1f5f9;
}

div[data-testid="stRadio"] label {
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(148, 163, 184, 0.25);
    border-radius: 10px;
    padding: 12px;
    margin-bottom: 8px;
}

div[data-testid="stRadio"] label:has(input:checked) {
    border-color: #38bdf8;
    background: rgba(56, 189, 248, 0.10);
}

.stButton button {
    background: linear-gradient(90deg, #087cf5, #0755d9);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: bold;
}

.stButton button:hover {
    background: #0ea5e9;
    color: white;
    border: none;
}

div[data-testid="stProgress"] > div > div {
    background-color: #22c55e;
}

</style>
""", unsafe_allow_html=True)


# Questions

questions = [

    {
        "q": "What is Python?",
        "options": [
            "Programming language",
            "Database",
            "Operating system",
            "Web browser"
        ],
        "ans": 1,
        "correct": "Programming language",
        "explanation": "Python is a programming language used to write programs."
    },

    {
        "q": "Which function is used to display output?",
        "options": ["read()", "print()", "input()", "display"],
        "ans": 2,
        "correct": "print()",
        "explanation": "print() shows output on the screen."
    },

    {
        "q": "Which function is used to get input from user?",
        "options": ["read()", "print()", "input()", "scan()"],
        "ans": 3,
        "correct": "input()",
        "explanation": "input() waits for the user to type something and returns it."
    },

    {
        "q": "Which keyword is used to define a function in Python?",
        "options": ["function", "def", "define", "fun"],
        "ans": 2,
        "correct": "def",
        "explanation": "def is the keyword that starts a function definition."
    },

    {
        "q": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "*", "-"],
        "ans": 2,
        "correct": "#",
        "explanation": "Python ignores everything after # on that line."
    },

    {
        "q": "Which datatype stores True or False value?",
        "options": ["int", "str", "bool", "float"],
        "ans": 3,
        "correct": "bool",
        "explanation": "bool can only hold True or False."
    },

    {
        "q": "Which loop is mainly used to iterate over a sequence?",
        "options": ["while", "for", "switch", "do-while"],
        "ans": 2,
        "correct": "for",
        "explanation": "A for loop goes through each item of a sequence one by one."
    },

    {
        "q": "Which data structure stores key-value pairs?",
        "options": ["list", "tuple", "dictionary", "set"],
        "ans": 3,
        "correct": "dictionary",
        "explanation": "A dictionary stores data as key-value pairs."
    },

    {
        "q": "Which operator is used to check equality?",
        "options": ["=", "==", "!=", ">="],
        "ans": 2,
        "correct": "==",
        "explanation": "== compares two values, while = assigns a value."
    },

    {
        "q": "Which keyword is used to exit the loop immediately?",
        "options": ["continue", "pass", "break", "exit"],
        "ans": 3,
        "correct": "break",
        "explanation": "break stops the loop right away."
    }

]


# Start a new quiz

def start_quiz():

    st.session_state.started = True

    st.session_state.finished = False

    st.session_state.question_index = 0

    st.session_state.score = 0

    st.session_state.submitted = False

    st.session_state.selected_answer = None


# Initialize session data

if "started" not in st.session_state:
    st.session_state.started = False

if "finished" not in st.session_state:
    st.session_state.finished = False

if "question_index" not in st.session_state:
    st.session_state.question_index = 0

if "score" not in st.session_state:
    st.session_state.score = 0

if "submitted" not in st.session_state:
    st.session_state.submitted = False

if "selected_answer" not in st.session_state:
    st.session_state.selected_answer = None


# Application heading

st.title("🧠 Python Quiz Application")

st.write("Test your Python knowledge with 10 multiple-choice questions.")

st.divider()


# Welcome page

if not st.session_state.started:

    st.subheader("Welcome to the Quiz!")

    name = st.text_input("Enter your name")

    if st.button("Start Quiz"):

        if name.strip():

            st.session_state.player_name = name.strip()

            start_quiz()

            st.rerun()

        else:

            st.warning("Please enter your name first.")


# Quiz page

elif not st.session_state.finished:

    index = st.session_state.question_index

    current_question = questions[index]

    st.write(f"Welcome, {st.session_state.player_name}!")

    st.progress((index + 1) / len(questions))

    st.subheader(f"Question {index + 1} / {len(questions)}")

    st.write(current_question["q"])

    st.divider()


    # Show answer options

    selected = st.radio(
        "Select your answer:",
        current_question["options"],
        key=f"answer_{index}",
        disabled=st.session_state.submitted
    )


    # Submit answer

    if not st.session_state.submitted:

        if st.button("Submit Answer"):

            selected_number = current_question["options"].index(selected) + 1

            st.session_state.selected_answer = selected_number

            if selected_number == current_question["ans"]:

                st.session_state.score += 1

            st.session_state.submitted = True

            st.rerun()


    # Show result after submission

    else:

        selected_number = st.session_state.selected_answer

        if selected_number == current_question["ans"]:

            st.success("Correct Answer!")

        else:

            st.error("Wrong Answer!")

            st.write("Correct answer:", current_question["correct"])


        st.info("Explanation: " + current_question["explanation"])

        st.write(f"Current Score: {st.session_state.score}")

        st.divider()


        # Move to next question

        if st.button("Next Quiz"):

            if index < len(questions) - 1:

                st.session_state.question_index += 1

                st.session_state.submitted = False

                st.session_state.selected_answer = None

            else:

                st.session_state.finished = True

            st.rerun()


# Final result page

else:

    score = st.session_state.score

    percentage = int(score * 100 / len(questions))

    if score >= 8:

        performance = "EXCELLENT !!"

    elif score >= 6:

        performance = "GREAT !!"

    elif score >= 4:

        performance = "GOOD"

    elif score >= 2:

        performance = "GOOD TRY, NEED IMPROVEMENT !!"

    else:

        performance = "BAD !, TRY AGAIN !"


    st.title("🏆 Quiz Completed!")

    st.write(f"Player: {st.session_state.player_name}")

    st.metric("Total Score", f"{score} / {len(questions)}")

    st.metric("Percentage", f"{percentage}%")

    st.subheader(f"Performance: {performance}")

# Restart quiz

    if st.button("Restart Quiz"):

        st.session_state.started = False

        st.session_state.finished = False

        st.session_state.question_index = 0

        st.session_state.score = 0

        st.session_state.submitted = False

        st.session_state.selected_answer = None

        st.rerun()
