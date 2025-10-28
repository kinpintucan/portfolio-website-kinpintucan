import os
import requests
from fastapi import APIRouter
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

router = APIRouter()

# Load API key - get your own API key from https://openweathermap.org/api
OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY')
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


@router.get("/")
def get_weather(city: str = "Makati"):
    """
    Get current weather data for a specified city.
    """
    if not OPENWEATHER_API_KEY:
        return {"error": "Missing OpenWeather API key. Please set OPENWEATHER_API_KEY in your environment."}

    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"  # temperature in Celsius
    }

    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
    except requests.RequestException as e:
        return {"error": f"Failed to retrieve weather data: {e}"}

    data = response.json()

    # Ensure required fields exist
    if "main" not in data or "weather" not in data:
        return {"error": "Unexpected API response format."}

    return {
        "city": data.get("name"),
        "temperature": data["main"].get("temp"),
        "description": data["weather"][0].get("description"),
        "humidity": data["main"].get("humidity"),
        "wind_speed": data["wind"].get("speed"),
    }
