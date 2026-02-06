import requests, os

def get_weather(city):
    key = os.getenv("OPENWEATHER_API_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={key}&units=metric"

    r = requests.get(url).json()

    return {
        "city": city,
        "temp": r["main"]["temp"],
        "condition": r["weather"][0]["description"]
    }
