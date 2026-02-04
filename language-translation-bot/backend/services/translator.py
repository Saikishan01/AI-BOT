import os
import requests


class TranslationError(Exception):
    pass


def translate_text(text, source, target):
    base_url = os.getenv("LIBRETRANSLATE_URL", "https://libretranslate.com")
    api_key = os.getenv("LIBRETRANSLATE_API_KEY", "")

    url = f"{base_url.rstrip('/')}/translate"
    payload = {
        "q": text,
        "source": source,
        "target": target,
        "format": "text",
    }
    if api_key:
        payload["api_key"] = api_key

    try:
        response = requests.post(url, json=payload, timeout=15)
        response.raise_for_status()
    except requests.RequestException as exc:
        raise TranslationError("Translation service unavailable") from exc

    data = response.json()
    translated_text = data.get("translatedText")
    if not translated_text:
        raise TranslationError("Invalid response from translation service")

    return translated_text
