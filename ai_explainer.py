import os
from openai import OpenAI

def explain_log(row):

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return "AI is not configured. Please set OPENAI_API_KEY."

    client = OpenAI(api_key=api_key)

    prompt = f"""
You are a security log analyst.

The application has already flagged this log.
Do not decide whether it is anomalous.

Timestamp: {row['timestamp']}
IP Address: {row['ip_address']}
Status: {row['status']}
Message: {row['message']}
Anomaly Score: {row['anomaly_score']}
Detection Reason: {row['reason']}

Explain in simple language:

1. What happened?
2. Likely root cause
3. Recommended next step

Do not invent information.
"""

    response = client.responses.create(
        model="gpt-5",
        input=prompt
    )

    return response.output_text