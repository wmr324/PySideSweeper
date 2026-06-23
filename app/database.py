# app/database.py
import sqlite3
from pydantic import BaseModel, Field, field_validator

class GameResultSchema(BaseModel):
    player_name: str = Field(..., min_length=2, max_length=15)
    difficulty: str
    shape: str
    score_time: int = Field(..., gt=0)

    @field_validator('player_name')
    @classmethod
    def name_must_be_alphanumeric(cls, v: str) -> str:
        v_stripped = v.strip()
        if not v_stripped.isalnum():
            raise ValueError('Imię może zawierać tylko litery i cyfry!')
        return v_stripped

class ScoreboardDatabase:
    def __init__(self, db_name="scores.db"):
        self.db_name = db_name
        self.init_db()

    def init_db(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS high_scores (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    player_name TEXT NOT NULL,
                    difficulty TEXT NOT NULL,
                    shape TEXT NOT NULL,
                    score_time INTEGER NOT NULL
                )
            """)
            conn.commit()

    def save_score(self, result: GameResultSchema):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO high_scores (player_name, difficulty, shape, score_time)
                VALUES (?, ?, ?, ?)
            """, (result.player_name, result.difficulty, result.shape, result.score_time))
            conn.commit()

    def get_top_scores(self, limit=10):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT player_name, difficulty, shape, score_time 
                FROM high_scores 
                ORDER BY score_time ASC 
                LIMIT ?
            """, (limit,))
            return cursor.fetchall()