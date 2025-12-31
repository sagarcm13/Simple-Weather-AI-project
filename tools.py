import os
import requests
from dotenv import load_dotenv
import re

load_dotenv()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")


def detect_weather_intent(text: str):
    text = text.lower()

    # Keywords that imply weather intent
    weather_keywords = ["weather", "temperature", "climate", "hot", "cold", "rain", "forecast"]

    if any(word in text for word in weather_keywords):
        # Try extracting city (simple approach — last word or after "in")
        city_match = re.search(r"in ([a-zA-Z\s]+)", text)
        if city_match:
            return city_match.group(1).strip()

        # If user typed like: "Bangalore weather"
        words = text.split()
        if "weather" in words and words.index("weather") != 0:
            return words[words.index("weather") - 1]

        return ""  # Intent detected, but no city found

    return None


def get_weather(city):
    if not WEATHER_API_KEY:
        return "Weather API Key is missing. Please set WEATHER_API_KEY in .env"

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data.get("cod") != 200:
            return f"Error fetching weather: {data.get('message', 'Unknown error')}"

        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        weather = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]

        # Custom message logic
        if temp > 35:
            remark = "It's extremely hot! Stay hydrated 🥵"
        elif temp > 25:
            remark = "Nice warm weather ☀️"
        elif temp > 15:
            remark = "Pleasant climate 🙂"
        else:
            remark = "It's pretty cold! Stay warm ❄️"

        return (
            f"Weather in {city.capitalize()}:\n"
            f"🌡 Temperature: {temp}°C (Feels like {feels_like}°C)\n"
            f"☁ Condition: {weather}\n"
            f"💧 Humidity: {humidity}%\n\n"
            f"{remark}"
        )

    except Exception as e:
        return f"Weather API Error: {e}"

def export_to_file(last_answer):
    if not last_answer:
        print("No answer to export yet.")
        return
    
    with open("answer.txt", "w") as f:
        f.write(last_answer)

    print("Answer exported to answer.txt successfully!")