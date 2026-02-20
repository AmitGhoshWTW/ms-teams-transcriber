import requests
from app.config import OLLAMA_URL, OLLAMA_MODEL


def generate_mom(transcript: str):

    prompt = f"""
You are a professional corporate meeting assistant.

From the transcript below, generate structured Minutes of Meeting (MOM) with:

1. Meeting Title (infer if possible)
2. Date (if mentioned)
3. Participants (if mentioned)
4. Agenda
5. Key Decisions
6. Action Items (with Owner if mentioned)
7. Risks / Concerns
8. Next Steps

Keep it structured and professional.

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