import json
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def ai_intent_analyzer(user_input):
    prompt = f"""
You are an AI intent detection and city-correction agent.

User message:
"{user_input}"

Your job:
1️⃣ If the user asks anything related to weather / climate / temperature / rain / humidity / forecast → intent = "weather"
2️⃣ Otherwise → intent = "chat"
3️⃣ If weather intent:
   - Detect city
   - If spelling is wrong, CORRECT IT to the most likely real city name
   - Capitalize properly
4️⃣ If no city mentioned → city = null

Return STRICT JSON only.
No markdown. No extra comments. No prose.

Examples:
{{"intent":"weather","city":"Bangalore"}}
{{"intent":"weather","city":"New York"}}
{{"intent":"chat","city":null}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text.strip()

    # Handles ```json ...``` accidental wrapping
    if text.startswith("```"):
        text = text.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(text)
    except Exception as e:
        print("Intent Parse Failed:", text, e)
        return {"intent": "chat", "city": None}
