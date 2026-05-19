import httpx
import os

WEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

async def get_weather(lat: float = 28.6139, lng: float = 77.2090) -> dict:
    if not WEATHER_API_KEY:
        return {"main": "Clear", "description": "clear sky", "temp": 30}
    try:
        async with httpx.AsyncClient() as client:
            r = await client.get(BASE_URL, params={
                "lat": lat, "lon": lng,
                "appid": WEATHER_API_KEY,
                "units": "metric"
            })
            data = r.json()
            return {
                "main": data["weather"][0]["main"],
                "description": data["weather"][0]["description"],
                "temp": data["main"]["temp"]
            }
    except Exception:
        return {"main": "Clear", "description": "clear sky", "temp": 30}