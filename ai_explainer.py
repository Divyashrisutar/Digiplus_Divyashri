import os
from dotenv import load_dotenv
from openai import OpenAI

# Load .env
load_dotenv()

# Get Grok API key
api_key = os.getenv("XAI_API_KEY")

if not api_key:
    raise ValueError("XAI_API_KEY not found. Check your .env file.")

# Connect to Grok
client = OpenAI(
    api_key=api_key,
    base_url="https://api.x.ai/v1"
)


def explain_log(log):
    prompt = f"""
You are a helpful log-analysis assistant.

Analyze the following log and explain it in simple language.

Log:
{log}

Give:
1. What happened
2. Possible cause
3. How to fix it
"""

    response = client.responses.create(
        model="grok-4.6",
        input=prompt
    )

    return response.output_text