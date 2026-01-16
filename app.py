import streamlit as st
import pandas as pd
from logic.planner import generate_study_plan
from logic.ai_tutor import generate_prompt
from logic.logger import log_study_activity



st.set_page_config(page_title="AI Study Companion", layout="centered")

st.title("📚 AI-Powered Personalized Study Companion")

df = pd.read_csv("data/study_data.csv")

st.subheader("📊 Study Data Preview")
st.dataframe(df.head())

st.subheader("🧠 Weak Topic Analysis")

summary = df.groupby(["Subject","Topic"])["QuizScore"].mean().reset_index()
summary["Status"] = summary["QuizScore"].apply(
    lambda x: "Weak" if x < 60 else "Medium" if x < 75 else "Strong"
)

st.dataframe(summary)

# Step 2: User Input
st.subheader("⏱️ Daily Study Time")
hours = st.slider("Select available study hours", 1, 8, 3)

# Step 3: Generate Study Plan
if st.button("Generate Personalized Study Plan"):
    plan = generate_study_plan(summary, hours)
    st.subheader("📅 Your Personalized Study Plan")
    st.dataframe(plan)


# Step 4: Generate AI Tutor Prompts
st.subheader("🤖 AI Study Assistant")

selected_subject = st.selectbox(
    "Choose Subject", summary["Subject"].unique()
)

filtered_topics = summary[summary["Subject"] == selected_subject]

selected_topic = st.selectbox(
    "Choose Topic", filtered_topics["Topic"].unique()
)

level = filtered_topics[
    filtered_topics["Topic"] == selected_topic
]["Status"].values[0]

st.write(f"Detected mastery level: **{level}**")

if st.button("Get AI Explanation"):
    prompt = generate_prompt(selected_subject, selected_topic, level)

    st.subheader("📘 Personalized Explanation Prompt")
    st.code(prompt)


st.subheader("📝 Log Today's Study")

study_hours = st.number_input(
    "Hours studied for this topic today",
    min_value=0.5,
    max_value=8.0,
    step=0.5
)

if st.button("Log Study Activity"):
    log_study_activity(
        selected_subject,
        selected_topic,
        study_hours
    )
    st.success("Study activity logged successfully!")


st.subheader("📈 Study Progress Over Time")

try:
    log_df = pd.read_csv("data/daily_log.csv")

    progress = log_df.groupby("Date")["Hours"].sum().reset_index()

    st.line_chart(progress.rename(columns={"Date": "index"}).set_index("index"))
except FileNotFoundError:
    st.info("No study data logged yet.")
