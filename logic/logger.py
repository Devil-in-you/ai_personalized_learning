import pandas as pd
from datetime import date

LOG_FILE = "data/daily_log.csv"

def log_study_activity(subject, topic, hours):
    today = date.today().isoformat()

    new_entry = pd.DataFrame([{
        "Date": today,
        "Subject": subject,
        "Topic": topic,
        "Hours": hours
    }])

    try:
        df = pd.read_csv(LOG_FILE)
        df = pd.concat([df, new_entry], ignore_index=True)
    except FileNotFoundError:
        df = new_entry

    df.to_csv(LOG_FILE, index=False)
