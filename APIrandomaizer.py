import os
import json
from google import genai
from google.genai import types

# Client initialize karein (API key environment variable se aayegi)
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

def generate_metadata_ai(paheli_text, jawab_text):
    prompt = f"""
    Aapko is Hindi paheli ke liye YouTube Shorts ka metadata tayar karna hai.
    Paheli: "{paheli_text}"
    Jawab: "{jawab_text}"

    Rules:
    1. Title: Catchy, maximum 70 characters, Hindi-English mix, 1 emoji, aur aakhiri me #shorts ho.
    2. Description: 2-3 short lines ka natural summary, context hint, aur 3 se 4 relevant hashtags. Spammy tag list mat banana.
    3. Tags: 5-8 relevant comma-separated tags ka array.
    """

    # Structured JSON response ke liye schema define karein
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema={
                "type": "OBJECT",
                "properties": {
                    "title": {"type": "STRING"},
                    "description": {"type": "STRING"},
                    "tags": {
                        "type": "ARRAY",
                        "items": {"type": "STRING"}
                    }
                },
                "required": ["title", "description", "tags"]
            }
        ),
    )

    return json.loads(response.text)

# Example use:
metadata = generate_metadata_ai(
    paheli_text="Katori pe katori, beta baap se bhi gora", 
    jawab_text="Nariyal"
)

print("AI TITLE:\n", metadata["title"])
print("\nAI DESCRIPTION:\n", metadata["description"])
print("\nAI TAGS:\n", metadata["tags"])
