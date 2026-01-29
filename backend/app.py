from contextlib import asynccontextmanager
from typing import Annotated, AsyncGenerator

import aiosqlite
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

DB_FILE = "database.db"


async def get_db() -> AsyncGenerator[aiosqlite.Connection, None]:
    async with aiosqlite.connect(DB_FILE) as db:
        yield db


async def create_db_and_tables() -> None:
    async with aiosqlite.connect(DB_FILE) as db:
        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                color TEXT NOT NULL,
                size TEXT NOT NULL,
                amount INTEGER NOT NULL
            )
        """
        )
        await db.commit()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)


app.add_middleware(
    CORSMiddleware,
    # TODO: add the URL of your frontend here
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class HoodieOrder(BaseModel):
    username: str
    color: str
    size: str
    amount: int


@app.post("/submit")
async def submit_order(
    order: HoodieOrder,
    database: Annotated[aiosqlite.Connection, Depends(get_db)],
) -> str:
    # TODO: insert the data from the form into the database, then return the new row id
    cursor = await database.execute(
        """
        INSERT INTO orders (username, size, color, amount)
        VALUES (?, ?, ?, ?)
        """,
        (order.username, order.size, order.color, order.amount),
    )
    await database.commit()  # Save changes

    # Get the last inserted row id
    row_id = cursor.lastrowid
    await cursor.close()

    return str(row_id)


@app.get("/order")
async def get_order(
    order_id: str,
    database: Annotated[aiosqlite.Connection, Depends(get_db)],
) -> HoodieOrder | None:
    # TODO: retrieve and return the order from the database, or None if it doesn't exist
    cursor = await database.execute(
        """
        SELECT username, size, color, amount
        FROM orders
        WHERE id = ?
        """,
        (order_id,),
    )
    row = await cursor.fetchone()
    await cursor.close()

    if row is None:
        return None  # FastAPI will return 200 with null

    # Map row to HoodieOrder
    order = HoodieOrder(username=row[0], size=row[1], color=row[2], amount=row[3])

    return order
