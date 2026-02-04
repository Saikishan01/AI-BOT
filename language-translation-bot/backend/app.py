from flask import Flask, jsonify, request
from flask_cors import CORS
from services.translator import TranslationError, translate_text

app = Flask(__name__)
CORS(app)

SUPPORTED_LANGUAGES = {"en", "es", "fr", "de", "hi"}


def validate_payload(payload):
    if not payload:
        return "Missing JSON payload"
    text = payload.get("text", "")
    source = payload.get("source", "")
    target = payload.get("target", "")

    if not isinstance(text, str) or not text.strip():
        return "Text is required"
    if source not in SUPPORTED_LANGUAGES:
        return "Invalid source language"
    if target not in SUPPORTED_LANGUAGES:
        return "Invalid target language"
    return None


@app.route("/api/translate", methods=["POST"])
def translate():
    payload = request.get_json(silent=True)
    error = validate_payload(payload)
    if error:
        return jsonify({"error": error}), 400

    try:
        translated_text = translate_text(
            payload["text"], payload["source"], payload["target"]
        )
    except TranslationError as exc:
        return jsonify({"error": str(exc)}), 500

    return jsonify({"translatedText": translated_text})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
