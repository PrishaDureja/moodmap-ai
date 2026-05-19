import re

VIBE_KEYWORDS = {
    "quiet": ["quiet", "peaceful", "calm", "chill", "serene", "relaxed", "silent"],
    "aesthetic": ["aesthetic", "cozy", "cute", "vibe", "artsy", "indie", "vintage"],
    "energetic": ["energetic", "fun", "lively", "party", "loud", "bustling"],
    "study": ["study", "work", "focus", "productive", "laptop"],
    "romantic": ["romantic", "date", "intimate", "cosy", "couple"],
    "outdoor": ["outdoor", "rooftop", "open air", "garden", "terrace"],
}

def parse_mood(raw_input: str, budget: int = None, social_mode: str = "solo"):
    text = raw_input.lower()

    # detect vibe
    detected_vibe = "aesthetic"
    for vibe, keywords in VIBE_KEYWORDS.items():
        if any(k in text for k in keywords):
            detected_vibe = vibe
            break

    # detect budget from text if not passed
    if not budget:
        numbers = re.findall(r'₹?\d+', text)
        if numbers:
            budget = int(re.sub(r'₹', '', numbers[-1]))
        else:
            budget = 1000

    # detect social mode from text
    if any(w in text for w in ["solo", "alone", "myself", "just me"]):
        social_mode = "solo"
    elif any(w in text for w in ["date", "partner", "girlfriend", "boyfriend"]):
        social_mode = "date"
    elif any(w in text for w in ["friends", "group", "gang", "squad"]):
        social_mode = "group"

    # detect indoor/outdoor preference
    indoor_outdoor = "any"
    if any(w in text for w in ["indoor", "ac", "inside"]):
        indoor_outdoor = "indoor"
    elif any(w in text for w in ["outdoor", "rooftop", "open air", "terrace"]):
        indoor_outdoor = "outdoor"

    return {
        "vibe": detected_vibe,
        "budget": budget,
        "social_mode": social_mode,
        "indoor_outdoor": indoor_outdoor,
        "raw": raw_input,
    }