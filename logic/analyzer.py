import pandas as pd

df = pd.read_csv("data/study_data.csv")

topic_summary = df.groupby(["Subject","Topic"]).agg(
    avg_score=("QuizScore","mean"),
    avg_time=("TimeSpent","mean")
).reset_index()

def detect_weak_topics(row):
    if row["avg_score"] < 60:
        return "Weak"
    elif row["avg_score"] < 75:
        return "Medium"
    else:
        return "Strong"

topic_summary["Status"] = topic_summary.apply(detect_weak_topics, axis=1)

print(topic_summary)
