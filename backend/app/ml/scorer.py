def score_place(place: dict, parsed_mood: dict, weather: dict) -> float:
    score = 0.0

    # rating score (max 25 points)
    rating = place.get("rating") or 0
    score += (rating / 5.0) * 25

    # reddit mentions (max 20 points)
    mentions = place.get("reddit_mentions") or 0
    score += min(mentions * 4, 20)

    # crowd signal (max 20 points)
    crowd = place.get("crowd_signal", "")
    if parsed_mood.get("vibe") in ["quiet", "study", "romantic"]:
        if crowd == "quiet":
            score += 20
        elif crowd == "moderate":
            score += 10
        elif crowd == "busy":
            score += 0
    else:
        if crowd == "busy":
            score += 20
        elif crowd == "moderate":
            score += 15
        elif crowd == "quiet":
            score += 10

    # weather fit (max 20 points)
    condition = weather.get("main", "").lower()
    indoor_outdoor = parsed_mood.get("indoor_outdoor", "any")
    if condition in ["rain", "drizzle", "thunderstorm"]:
        if indoor_outdoor != "outdoor":
            score += 20
    else:
        score += 15

    # price level fit (max 15 points)
    price_level = place.get("price_level") or 2
    budget = parsed_mood.get("budget") or 1000
    if budget < 500 and price_level <= 1:
        score += 15
    elif budget < 1000 and price_level <= 2:
        score += 15
    elif budget >= 1000 and price_level <= 3:
        score += 15
    else:
        score += 5

    return round(score, 2)


def build_why_this(place: dict, parsed_mood: dict, weather: dict) -> str:
    reasons = []

    if place.get("reddit_mentions", 0) > 0:
        reasons.append(f"mentioned {place['reddit_mentions']}x on r/Delhi this month")

    crowd = place.get("crowd_signal", "")
    if crowd == "quiet" and parsed_mood.get("vibe") in ["quiet", "study"]:
        reasons.append("usually quiet — matches your vibe")
    elif crowd == "busy" and parsed_mood.get("vibe") == "energetic":
        reasons.append("lively crowd — matches your energy")

    condition = weather.get("main", "").lower()
    if condition in ["rain", "drizzle"]:
        reasons.append("good indoor spot given the rain")

    if place.get("rating", 0) >= 4.3:
        reasons.append(f"highly rated at {place['rating']}")

    if not reasons:
        reasons.append("good match for your mood and budget")

    return " · ".join(reasons)