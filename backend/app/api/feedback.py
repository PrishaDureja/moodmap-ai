from fastapi import APIRouter, Depends
from app.models.schemas import FeedbackRequest
from app.models.database import get_db

router = APIRouter()

@router.post("/")
async def submit_feedback(request: FeedbackRequest, db=Depends(get_db)):
    async with db:
        await db.execute(
            """INSERT INTO feedback
            (place_id, mood_match, vibe_right, would_return)
            VALUES (?, ?, ?, ?)""",
            (
                request.place_id,
                request.mood_match,
                request.vibe_right,
                request.would_return,
            )
        )
        await db.commit()

    # calculate a simple score from the 3 taps
    score = (request.mood_match + request.vibe_right + request.would_return) / 3

    return {
        "status": "saved",
        "score": round(score, 2),
        "message": "Thanks! MoodMap will learn from this."
    }

@router.get("/history")
async def get_feedback_history(db=Depends(get_db)):
    async with db:
        cursor = await db.execute(
            """SELECT f.*, p.name as place_name
            FROM feedback f
            JOIN places p ON f.place_id = p.id
            ORDER BY f.created_at DESC"""
        )
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]