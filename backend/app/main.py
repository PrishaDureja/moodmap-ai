from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import mood, places, feedback
from app.models.database import init_db

app = FastAPI(
    title="MoodMap AI+",
    description="Emotion-aware lifestyle recommendation engine",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    await init_db()

app.include_router(mood.router, prefix="/api/mood", tags=["mood"])
app.include_router(places.router, prefix="/api/places", tags=["places"])
app.include_router(feedback.router, prefix="/api/feedback", tags=["feedback"])

@app.get("/")
def root():
    return {"status": "MoodMap AI+ backend is running"}

@app.get("/health")
def health():
    return {"status": "ok"}