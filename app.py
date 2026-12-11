import streamlit as st
import random

st.set_page_config(
    page_title="Quiz Master",
    page_icon="🎮",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #10102b, #25255c);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.stButton button {
    background: #673de6;
    color: white;
    border-radius: 12px;
    width: 100%;
    border: none;
    padding: 12px;
}
</style>
""", unsafe_allow_html=True)

questions = {
    "General Knowledge": [
        {
            "q": "भारत की राजधानी क्या है?",
            "options": ["मुंबई", "दिल्ली", "पटना", "जयपुर"],
            "answer": "दिल्ली"
        },
        {
            "q": "भारत का राष्ट्रीय पशु कौन है?",
            "options": ["शेर", "बाघ", "हाथी", "घोड़ा"],
            "answer": "बाघ"
        }
    ],
    "Science": [
        {
            "q": "पानी का रासायनिक सूत्र क्या है?",
            "options": ["CO2", "O2", "H2O", "NaCl"],
            "answer": "H2O"
        }
    ],
    "Computer": [
        {
            "q": "कंप्यूटर का दिमाग किसे कहते हैं?",
            "options": ["Mouse", "CPU", "Monitor", "Keyboard"],
            "answer": "CPU"
        }
    ]
}

if "started" not in st.session_state:
    st.session_state.started = False

if "score" not in st.session_state:
    st.session_state.score = 0

if "index" not in st.session_state:
    st.session_state.index = 0

if "quiz" not in st.session_state:
    st.session_state.quiz = []

st.title("🎮 QUIZ MASTER")
st.caption("Test Your Knowledge | Play & Learn")

if not st.session_state.started:

    st.subheader("Welcome to Quiz Master!")

    name = st.text_input("Enter Your Name")

    category = st.selectbox(
        "Choose Category",
        list(questions.keys())
    )

    if st.button("🚀 START GAME"):

        if name.strip():
            st.session_state.name = name
            st.session_state.quiz = random.sample(
                questions[category],
                len(questions[category])
            )
            st.session_state.score = 0
            st.session_state.index = 0
            st.session_state.started = True
            st.rerun()
        else:
            st.warning("Please enter your name!")

else:

    quiz = st.session_state.quiz
    index = st.session_state.index

    if index < len(quiz):

        q = quiz[index]

        st.write("Player:", st.session_state.name)

        st.progress((index + 1) / len(quiz))

        st.subheader(
            f"Question {index + 1}: {q['q']}"
        )

        choice = st.radio(
            "Choose your answer:",
            q["options"],
            key=f"question_{index}"
        )

        if st.button("SUBMIT ANSWER"):

            if choice == q["answer"]:
                st.session_state.score += 1
                st.success("Correct Answer! 🎉")
            else:
                st.error("Wrong Answer!")
                st.info("Correct answer: " + q["answer"])

            st.session_state.index += 1
            st.rerun()

    else:

        st.balloons()

        st.title("🏆 GAME COMPLETED!")

        st.subheader(st.session_state.name)

        st.metric(
            "YOUR SCORE",
            f"{st.session_state.score}/{len(quiz)}"
        )

        if st.button("🔄 PLAY AGAIN"):
            st.session_state.started = False
            st.session_state.index = 0
            st.session_state.score = 0
            st.rerun()