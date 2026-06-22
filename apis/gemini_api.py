from google import genai

from utils.env_config import get_env, load_project_env

load_project_env()

_api_key = get_env("GEMINI_API_KEY")
_client: genai.Client | None = None

if _api_key:
    _client = genai.Client(api_key=_api_key)


def emergency_chat(query: str) -> str | None:
    """Get emergency disaster guidance from Gemini."""
    if not _client:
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
        response = _client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        return response.text
    except Exception as exc:
        print(f"[gemini] emergency_chat error: {exc}")
        return None
