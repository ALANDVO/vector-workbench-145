"""nb3.py - Python 3 stdlib-only research visualization helper.

Usage (from skills/research-visuals/):
    python3 scripts/nb3.py
    or: ./scripts/nb3.py

Requires GEMINI_API_KEY environment variable set.
Uses only Python 3 stdlib - no external dependencies.
"""

import os
import sys
import json
import urllib.request
import urllib.error

# Gemini API configuration
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    print("ERROR: GEMINI_API_KEY environment variable not set", file=sys.stderr)
    sys.exit(1)

GEMINI_ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"


def research_visualize(topic: str, language: str = "en") -> str:
    """Generate a research visualization summary for the given topic and language.

    Uses the Gemini API via stdlib urllib. Returns a plain-text summary
    suitable for further processing or display.
    """
    if language not in ("en", "fr", "es", "de", "zh", "ja"):
        language = "en"

    # Build the prompt based on language
    if language == "en":
        prompt = f"Provide a concise research summary of: {topic}. Structure with: 1) Key findings, 2) Implications, 3) Potential next steps. Keep it under 300 words."
    elif language == "fr":
        prompt = f"Fournissez un résumé de recherche concis sur : {topic}. Structurez avec : 1) Résultats clés, 2) Implications, 3) Prochaines étapes possibles. Gardez-le sous 300 mots."
    elif language == "es":
        prompt = f"Proporcione un resumen de investigación conciso sobre: {topic}. Estructure con: 1) Hallazgos clave, 2) Implicaciones, 3) Siguientes pasos. Manténgalo bajo 300 palabras."
    else:
        prompt = f"Provide a concise research summary of: {topic}. Structure with: 1) Key findings, 2) Implications, 3) Potential next steps. Keep it under 300 words."

    # Build request body
    body = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "temperature": 0.7,
        "maxOutputTokens": 512,
    }

    qs = urllib.parse.urlencode({"key": GEMINI_API_KEY})
    url = f"{GEMINI_ENDPOINT}?{qs}"

    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if data.get("candidates") and len(data["candidates"]) > 0:
                text = data["candidates"][0]["content"]["parts"][0]["text"]
                return text
            return "No response from Gemini API"
    except urllib.error.HTTPError as e:
        body_text = e.read().decode("utf-8") if e.fp else "unknown"
        return f"HTTP error {e.code}: {body_text}"
    except Exception as e:
        return f"Error: {e}"


def main():
    """CLI entry point when invoked as ./scripts/nb3.py."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Research visualization helper using Gemini API"
    )
    parser.add_argument(
        "--topic", default="AI model demos", help="Research topic"
    )
    parser.add_argument(
        "--language", default="en", help="Language code (en, fr, es, de, zh, ja)"
    )
    parser.add_argument(
        "--output", default="visualizations", help="Output directory name"
    )
    args = parser.parse_args()

    result = research_visualize(args.topic, args.language)
    print(result)

    # Create output dir marker
    try:
        os.makedirs(args.output, exist_ok=True)
        print(f"\nOutput directory ready: {args.output}/", file=sys.stderr)
    except OSError as e:
        print(f"Warning: could not create output dir: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
