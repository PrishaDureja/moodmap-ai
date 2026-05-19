import httpx
import os

PLACES_API_KEY = os.getenv("GOOGLE_PLACES_API_KEY", "")
BASE_URL = "https://maps.googleapis.com/maps/api/place/nearbysearch/json"

VIBE_TO_KEYWORD = {
    "quiet": "quiet cafe",
    "aesthetic": "aesthetic cafe",
    "study": "study cafe",
    "romantic": "romantic restaurant",
    "energetic": "lively restaurant",
    "outdoor": "rooftop cafe",
}

async def search_places(vibe: str, lat: float, lng: float) -> list:
    if not PLACES_API_KEY:
        return _mock_places()
    keyword = VIBE_TO_KEYWORD.get(vibe, "cafe")
    try:
        async with httpx.AsyncClient() as client:
            r = await client.get(BASE_URL, params={
                "location": f"{lat},{lng}",
                "radius": 3000,
                "keyword": keyword,
                "key": PLACES_API_KEY,
            })
            data = r.json()
            places = []
            for p in data.get("results", [])[:10]:
                photo_url = None
                if p.get("photos"):
                    ref = p["photos"][0]["photo_reference"]
                    photo_url = f"https://maps.googleapis.com/maps/api/place/photo?maxwidth=400&photoreference={ref}&key={PLACES_API_KEY}"
                places.append({
                    "google_place_id": p["place_id"],
                    "name": p["name"],
                    "address": p.get("vicinity"),
                    "lat": p["geometry"]["location"]["lat"],
                    "lng": p["geometry"]["location"]["lng"],
                    "rating": p.get("rating"),
                    "price_level": p.get("price_level"),
                    "photo_url": photo_url,
                    "is_open": p.get("opening_hours", {}).get("open_now"),
                    "crowd_signal": "moderate",
                    "reddit_mentions": 0,
                    "reddit_sentiment": "neutral",
                })
            return places
    except Exception:
        return _mock_places()

def _mock_places():
    return [
        {"google_place_id": "mock1", "name": "The Brew Room", "address": "Hauz Khas, Delhi", "lat": 28.55, "lng": 77.20, "rating": 4.4, "price_level": 2, "photo_url": None, "is_open": True, "crowd_signal": "quiet", "reddit_mentions": 3, "reddit_sentiment": "positive"},
        {"google_place_id": "mock2", "name": "Kunzum Travel Cafe", "address": "Hauz Khas Village", "lat": 28.55, "lng": 77.21, "rating": 4.2, "price_level": 1, "photo_url": None, "is_open": True, "crowd_signal": "moderate", "reddit_mentions": 1, "reddit_sentiment": "positive"},
        {"google_place_id": "mock3", "name": "Cafe Lota", "address": "Pragati Maidan, Delhi", "lat": 28.61, "lng": 77.24, "rating": 4.5, "price_level": 2, "photo_url": None, "is_open": True, "crowd_signal": "busy", "reddit_mentions": 5, "reddit_sentiment": "positive"},
    ]