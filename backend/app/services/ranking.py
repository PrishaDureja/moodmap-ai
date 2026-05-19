from app.ml.scorer import score_place, build_why_this

def rank_places(places: list, parsed_mood: dict, weather: dict) -> list:
    for place in places:
        place["score"] = score_place(place, parsed_mood, weather)
        place["why_this"] = build_why_this(place, parsed_mood, weather)

    ranked = sorted(places, key=lambda x: x["score"], reverse=True)
    return ranked