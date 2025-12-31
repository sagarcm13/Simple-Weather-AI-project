import os
from dotenv import load_dotenv
from google import genai
from tools import export_to_file, get_weather
from agent import ai_intent_analyzer


load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

last_answer = ""

def ask_gemini(question):
    global last_answer
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=question
        )
        
        answer = response.text
        last_answer = answer
        return answer
    
    except Exception as e:
        return f"Error: {e}"



print("Gemini AI Assistant Ready!")
print("Type your question or 'export' to save last answer. Type 'exit' to quit.")

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    
    elif user_input.lower() == "export":
        export_to_file(last_answer)
        continue

    # Detect weather intent
    intent_data = ai_intent_analyzer(user_input)

    if intent_data["intent"] == "weather":
        city = intent_data["city"]

        if not city:
            print("\nAI: Which city? (e.g., Weather in Bangalore)")
            continue
        
        reply = get_weather(city)
        print("\nAI:", reply)
        last_answer = reply
        continue

    # Otherwise normal AI response
    reply = ask_gemini(user_input)
    print("\nAI:", reply)

