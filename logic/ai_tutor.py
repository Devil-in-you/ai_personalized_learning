def generate_prompt(subject, topic, level):
    if level == "Weak":
        style = "Explain in very simple terms with examples."
    elif level == "Medium":
        style = "Explain in an exam-oriented manner with key points."
    else:
        style = "Explain in an advanced way with depth and practical insights."

    prompt = f"""
You are an AI tutor helping a BTech student.

Subject: {subject}
Topic: {topic}
Student Level: {level}

Instruction:
{style}
Keep the explanation concise and structured.
"""
    return prompt

print(generate_prompt("DBMS", "Normalization", "Weak"))
