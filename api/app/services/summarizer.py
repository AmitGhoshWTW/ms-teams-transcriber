import requests
from app.config import OLLAMA_URL, OLLAMA_MODEL


def generate_summary(transcript: str):

    prompt = f"""
You are an expert meeting summarizer.

Generate:
- Executive Summary (5-8 lines)
- Key Discussion Points (bullet points)

Transcript:
{transcript}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]