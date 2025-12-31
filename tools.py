import os
import requests
from dotenv import load_dotenv

load_dotenv()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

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