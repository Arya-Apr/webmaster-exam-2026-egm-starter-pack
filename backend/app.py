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
        await db.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                colour TEXT NOT NULL,
                size TEXT NOT NULL,
                amount INTEGER NOT NULL
            )
        """)
        await db.commit()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)


app.add_middleware(
    CORSMiddleware,
    # TODO: add the URL of your frontend here
    allow_origins=[""],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class HoodieOrder(BaseModel):
    username: str
    colour: str
    size: str
    amount: int


@app.post("/submit")
def submit_order(
    order: HoodieOrder,
    database: Annotated[aiosqlite.Connection, Depends(get_db)],
) -> str:
    # TODO: insert the data from the form into the database, then return the new row id
    pass


@app.get("/order")
def get_order(
    order_id: str,
    database: Annotated[aiosqlite.Connection, Depends(get_db)],
) -> HoodieOrder | None:
    # TODO: retrieve and return the order from the database, or None if it doesn't exist
    pass
