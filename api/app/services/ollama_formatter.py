import requests
from app.config import OLLAMA_URL, OLLAMA_MODEL

def format_transcript(raw_text: str):

    prompt = f"""
You are a professional meeting transcript formatter.

Tasks:
1. Clean grammar.
2. Format properly in paragraphs.
3. Add speaker placeholders like Speaker 1, Speaker 2.
4. Keep meaning unchanged.

Transcript:
{raw_text}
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