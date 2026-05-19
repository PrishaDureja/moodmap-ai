from fastapi import APIRouter, Depends
from app.models.schemas import MoodRequest
from app.models.database import get_db
from app.ml.mood_parser import parse_mood
from app.services.weather import get_weather
from app.services.places import search_places
from app.services.ranking import rank_places

router = APIRouter()

@router.post("/search")
async def mood_search(request: MoodRequest, db=Depends(get_db)):
    # Step 1 — parse mood from raw text
    parsed = parse_mood(request.raw_input, request.budget, request.social_mode)

    # Step 2 — get live weather in Delhi
    weather = await get_weather(request.lat, request.lng)

    # Step 3 — fetch places from Google
    places = await search_places(parsed["vibe"], request.lat, request.lng)

    # Step 4 — rank places
    ranked = rank_places(places, parsed, weather)

    # Step 5 — save search to DB
    async with db:
        await db.execute(
            """INSERT INTO mood_searches
            (raw_input, vibe, budget, social_mode, weather_context)
            VALUES (?, ?, ?, ?, ?)""",
            (
                request.raw_input,
                parsed["vibe"],
                parsed["budget"],
                parsed["social_mode"],
                weather.get("description", ""),
            )
        )
        await db.commit()

    return {
        "parsed_mood": parsed,
        "weather": weather,
        "results": ranked[:3]
    }