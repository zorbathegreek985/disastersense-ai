from google import genai

from utils.env_config import get_env, load_project_env

load_project_env()

_api_key = get_env("GEMINI_API_KEY")
_client: genai.Client | None = None

if _api_key:
    _client = genai.Client(api_key=_api_key)


def translate_to_hindi(text: str) -> str:
    """Translate text to Hindi using Gemini."""
    if not _client or not text:
        return text

    prompt = (
        "Translate the following text into Hindi. "
        "Return only the Hindi translation, no explanations.\n\n"
        f"{text}"
    )

    try:
        response = _client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        return response.text or text
    except Exception as exc:
        print(f"[gemini] translate error: {exc}")
        return text
