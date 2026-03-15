import aiosqlite

from database.db import DB_PATH


async def create_participant(full_name: str) -> int:
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            "INSERT INTO participants (full_name) VALUES (?)",
            (full_name,)
        )
        await db.commit()
        return cursor.lastrowid


async def add_participant_photo(participant_id: int, telegram_file_id: str, position: int) -> None:
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            """
            INSERT INTO participant_photos (participant_id, telegram_file_id, position)
            VALUES (?, ?, ?)
            """,
            (participant_id, telegram_file_id, position)
        )
        await db.commit()


async def get_all_participants() -> list[tuple]:
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute("""
            SELECT p.id, p.full_name, COUNT(v.id) as votes_count
            FROM participants p
            LEFT JOIN votes v ON v.participant_id = p.id
            WHERE p.is_active = 1
            GROUP BY p.id, p.full_name
            ORDER BY p.id ASC
        """)
        return await cursor.fetchall()


async def get_participant_by_id(participant_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute("""
            SELECT id, full_name
            FROM participants
            WHERE id = ? AND is_active = 1
        """, (participant_id,))
        return await cursor.fetchone()


async def get_participant_photos(participant_id: int) -> list[str]:
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute("""
            SELECT telegram_file_id
            FROM participant_photos
            WHERE participant_id = ?
            ORDER BY position ASC
        """, (participant_id,))
        rows = await cursor.fetchall()
        return [row[0] for row in rows]