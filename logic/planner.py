import pandas as pd

def generate_study_plan(summary_df, total_hours):
    plan = []

    weights = {
        "Weak": 3,
        "Medium": 2,
        "Strong": 1
    }

    summary_df["Weight"] = summary_df["Status"].map(weights)
    total_weight = summary_df["Weight"].sum()

    for _, row in summary_df.iterrows():
        allocated_time = (row["Weight"] / total_weight) * total_hours
        plan.append([
            row["Subject"],
            row["Topic"],
            row["Status"],
            round(allocated_time, 2)
        ])

    return pd.DataFrame(
        plan,
        columns=["Subject","Topic","Status","Hours Allocated"]
    )
