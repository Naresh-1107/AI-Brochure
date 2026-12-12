import os
from dotenv import load_dotenv
from openai import OpenAI
from prompts import brochure_prompt

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    max_retries=0
)

SKIP_KEYWORDS = ("tts", "image", "embedding", "aqa", "vision", "audio", "robotics")


def _get_available_models() -> list[str]:
    all_models = [
        m.id.replace("models/", "")
        for m in client.models.list()
        if ("gemini" in m.id.lower() or "gemma" in m.id.lower())
        and not any(bad in m.id.lower() for bad in SKIP_KEYWORDS)
    ]
    return sorted(
        all_models,
        key=lambda x: ("lite" not in x, "gemma" not in x, "3.5" not in x)
    )


def generate_brochure(company_name: str, content: str, tone: str = "Professional & Corporate") -> str:
    """Sends scraped company info to the LLM and returns the generated brochure."""
    messages = brochure_prompt(company_name, content, tone=tone)
    models = _get_available_models()

    for model_name in models:
        try:
            response = client.chat.completions.create(
                model=model_name,
                messages=messages,
                temperature=0.3
            )
            return response.choices[0].message.content.strip()
        except Exception:
            continue

    raise RuntimeError("All available LLM models are currently busy (503). Please try again shortly.")