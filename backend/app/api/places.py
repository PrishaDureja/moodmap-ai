from fastapi import APIRouter, Depends
from app.models.schemas import RejectionRequest
from app.models.database import get_db
from datetime import datetime, timedelta

router = APIRouter()

@router.get("/")
async def get_places(db=Depends(get_db)):
    async with db:
        cursor = await db.execute("SELECT * FROM places ORDER BY rating DESC")
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

@router.post("/reject")
async def reject_place(request: RejectionRequest, db=Depends(get_db)):
    # remembers rejection for 7 days then auto forgets
    forget_at = datetime.now() + timedelta(days=7)
    async with db:
        await db.execute(
            """INSERT INTO rejections (place_id, reason, forget_at)
            VALUES (?, ?, ?)""",
            (request.place_id, request.reason, forget_at)
        )
        await db.commit()
    return {"status": "noted", "forget_at": forget_at.isoformat()}

@router.get("/rejected")
async def get_rejected(db=Depends(get_db)):
    # only return rejections that haven't expired yet
    async with db:
        cursor = await db.execute(
            """SELECT r.place_id, r.reason, r.forget_at, p.name
            FROM rejections r
            JOIN places p ON r.place_id = p.id
            WHERE r.forget_at > CURRENT_TIMESTAMP"""
        )
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]