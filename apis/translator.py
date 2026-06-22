import os

import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

_api_key = os.getenv("GEMINI_API_KEY")
_model = None

if _api_key:
    genai.configure(api_key=_api_key)
    _model = genai.GenerativeModel("gemini-2.5-flash")


def translate_to_hindi(text: str) -> str:
    """Translate text to Hindi using Gemini."""
    if not _model or not text:
        return text

    prompt = (
        "Translate the following text into Hindi. "
        "Return only the Hindi translation, no explanations.\n\n"
        f"{text}"
    )

    try:
        response = _model.generate_content(prompt)
        return response.text or text
    except Exception:
        return text
