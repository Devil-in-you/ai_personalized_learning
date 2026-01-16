import pandas as pd
import random

subjects = ["DBMS", "OS", "ML"]
topics = {
    "DBMS": ["Normalization", "SQL", "Transactions"],
    "OS": ["CPU Scheduling", "Deadlocks", "Memory"],
    "ML": ["Linear Regression", "Overfitting", "Metrics"]
}

data = []

for _ in range(80):
    subject = random.choice(subjects)
    topic = random.choice(topics[subject])
    time_spent = random.randint(30, 120)
    quiz_score = random.randint(40, 95)

    data.append([subject, topic, time_spent, quiz_score])

df = pd.DataFrame(
    data,
    columns=["Subject", "Topic", "TimeSpent", "QuizScore"]
)

df.to_csv("data/study_data.csv", index=False)
print("Dataset generated successfully!")
