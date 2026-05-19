import aiosqlite
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "../../data/moodmap.db")

async def get_db():
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        yield db

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.executescript("""
            CREATE TABLE IF NOT EXISTS mood_searches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                raw_input TEXT NOT NULL,
                vibe TEXT,
                budget INTEGER,
                social_mode TEXT,
                weather_context TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS places (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                google_place_id TEXT UNIQUE,
                name TEXT NOT NULL,
                address TEXT,
                lat REAL,
                lng REAL,
                rating REAL,
                price_level INTEGER,
                photo_url TEXT,
                is_open INTEGER,
                crowd_signal TEXT,
                reddit_mentions INTEGER DEFAULT 0,
                reddit_sentiment TEXT,
                last_scraped TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                place_id INTEGER REFERENCES places(id),
                mood_match INTEGER,
                vibe_right INTEGER,
                would_return INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS rejections (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                place_id INTEGER REFERENCES places(id),
                reason TEXT,
                rejected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                forget_at TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS user_preferences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                preferred_vibes TEXT,
                preferred_price_level INTEGER,
                preferred_social_mode TEXT,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        await db.commit()