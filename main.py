import os
from dotenv import load_dotenv
from google import genai
from tools import export_to_file, get_weather, detect_weather_intent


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
    city = detect_weather_intent(user_input)

    if city is not None:
        if city == "":
            print("\nAI: Please tell me the city name. Example: What's the weather in Bangalore?")
        else:
            reply = get_weather(city)
            print("\nAI:", reply)
        continue

    # Otherwise normal AI response
    reply = ask_gemini(user_input)
    print("\nAI:", reply)

