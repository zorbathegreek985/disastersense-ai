import os

import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

_api_key = os.getenv("GEMINI_API_KEY")
_model = None

if _api_key:
    genai.configure(api_key=_api_key)
    _model = genai.GenerativeModel("gemini-2.5-flash")


def emergency_chat(query: str) -> str | None:
    """Get emergency disaster guidance from Gemini."""
    if not _model:
        return None

    if not query or not query.strip():
        return None

    prompt = f"""You are an emergency disaster response expert.

User Question:
{query.strip()}

Provide:
1. Emergency Checklist
2. Evacuation Guidance
3. Safety Tips

Keep the response practical and concise."""

    try:
        response = _model.generate_content(prompt)
        return response.text
    except Exception:
        return None
