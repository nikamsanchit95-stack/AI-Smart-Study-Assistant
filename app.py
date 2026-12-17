
import os
import streamlit as st
from google import genai

# ---------------- CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Smart Study Assistant",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 AI Smart Study Assistant")
st.caption("Your personal AI-powered learning companion | SDG 4: Quality Education")

api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Please configure Colab Secrets.")
    st.stop()

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"


# ---------------- GEMINI FUNCTION ----------------

def ask_gemini(prompt):
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )
        return response.text

    except Exception as e:
        return f"Something went wrong: {str(e)}"


# ---------------- SIDEBAR ----------------

st.sidebar.title("📚 Navigation")

page = st.sidebar.radio(
    "Choose a feature",
    [
        "Dashboard",
        "AI Tutor",
        "Question Answering",
        "Quiz Generator",
        "Study Planner",
        "Resource Recommendation"
    ]
)


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.header("Welcome to Your Smart Study Assistant!")

    st.write(
        "This application helps students learn better using "
        "Artificial Intelligence."
    )

    st.subheader("Available Features")

    col1, col2 = st.columns(2)

    with col1:
        st.info("📖 AI Tutor\n\nUnderstand difficult topics in simple language.")

        st.info("❓ Question Answering\n\nGet answers to academic questions.")

        st.info("📝 Quiz Generator\n\nGenerate topic-based MCQs.")

    with col2:
        st.info("📅 Study Planner\n\nCreate a personalized study timetable.")

        st.info("🔍 Resource Recommendation\n\nDiscover useful learning resources.")

    st.success("Start learning by selecting a feature from the sidebar.")


# ---------------- AI TUTOR ----------------

elif page == "AI Tutor":

    st.header("📖 AI Tutor")

    topic = st.text_input("Enter the topic you want to learn")

    level = st.selectbox(
        "Select your learning level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("Explain Topic"):

        if topic.strip():

            with st.spinner("Your AI tutor is preparing an explanation..."):

                prompt = f"""
                Act as a friendly teacher.

                Explain {topic} to a {level} level student.

                Include:
                1. Simple definition
                2. Important key points
                3. Real-life example
                4. Short summary

                Use easy language.
                """

                answer = ask_gemini(prompt)

            st.markdown(answer)

        else:
            st.warning("Please enter a topic.")


# ---------------- QUESTION ANSWERING ----------------

elif page == "Question Answering":

    st.header("❓ Academic Question Answering")

    question = st.text_area(
        "Enter your academic question",
        placeholder="Example: What is Machine Learning?"
    )

    if st.button("Get Answer"):

        if question.strip():

            with st.spinner("Finding your answer..."):

                prompt = f"""
                You are an academic AI assistant.

                Answer this student's question:

                {question}

                Give:
                1. A clear explanation
                2. Important points
                3. An example where useful

                Use simple student-friendly language.
                """

                answer = ask_gemini(prompt)

            st.markdown(answer)

        else:
            st.warning("Please enter a question.")


# ---------------- QUIZ GENERATOR ----------------

elif page == "Quiz Generator":

    st.header("📝 AI Quiz Generator")

    topic = st.text_input("Enter quiz topic")

    difficulty = st.selectbox(
        "Choose difficulty",
        ["Easy", "Medium", "Hard"]
    )

    number = st.selectbox(
        "Number of questions",
        [3, 5, 10]
    )

    if st.button("Generate Quiz"):

        if topic.strip():

            with st.spinner("Generating your quiz..."):

                prompt = f"""
                Create {number} multiple-choice questions about {topic}.

                Difficulty: {difficulty}

                For every question provide:
                - Question
                - Four options labelled A, B, C and D
                - Correct answer
                - Short explanation

                Make sure the questions are accurate and educational.
                """

                quiz = ask_gemini(prompt)

            st.session_state["generated_quiz"] = quiz

        else:
            st.warning("Please enter a topic.")

    if "generated_quiz" in st.session_state:
        st.subheader("Your Generated Quiz")
        st.markdown(st.session_state["generated_quiz"])


# ---------------- STUDY PLANNER ----------------

elif page == "Study Planner":

    st.header("📅 Personalized Study Planner")

    subjects = st.text_area(
        "Enter your subjects",
        placeholder="Example: DBMS, Machine Learning, DSCT, PLP"
    )

    hours = st.number_input(
        "Available study hours per day",
        min_value=1,
        max_value=15,
        value=3
    )

    goal = st.text_input(
        "Your study goal",
        placeholder="Example: Prepare for end-semester exams"
    )

    if st.button("Create Study Plan"):

        if subjects.strip() and goal.strip():

            with st.spinner("Creating your personalized study plan..."):

                prompt = f"""
                Create a practical weekly study timetable.

                Subjects: {subjects}
                Available hours per day: {hours}
                Goal: {goal}

                Include:
                - Day
                - Subject
                - Study topic or activity
                - Time allocation

                Use a clear Markdown table.
                Distribute study time sensibly.
                Include short breaks and revision.
                """

                plan = ask_gemini(prompt)

            st.markdown(plan)

        else:
            st.warning("Please enter your subjects and study goal.")


# ---------------- RESOURCE RECOMMENDATION ----------------

elif page == "Resource Recommendation":

    st.header("🔍 Learning Resource Recommendation")

    topic = st.text_input("Enter the topic")

    level = st.selectbox(
        "Choose your learning level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("Recommend Resources"):

        if topic.strip():

            with st.spinner("Finding useful learning resources..."):

                prompt = f"""
                Recommend learning resources for {topic}.

                Student level: {level}

                Include:
                1. Recommended books
                2. Useful YouTube channels
                3. Practice websites
                4. Suggested learning order

                Do not invent website URLs.
                If you cannot verify a direct URL, provide
                the name of the resource or a search phrase instead.
                """

                resources = ask_gemini(prompt)

            st.markdown(resources)

        else:
            st.warning("Please enter a topic.")


# ---------------- FOOTER ----------------

st.sidebar.markdown("---")
st.sidebar.caption("Powered by Google Gemini")
st.sidebar.caption("UN SDG 4: Quality Education")
