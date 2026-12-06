import sqlite3
import asyncio

from sqlalchemy import String
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import mapped_column

from sqlalchemy.orm import Session

from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.ext.asyncio import async_sessionmaker

from contextlib import asynccontextmanager

class Base(AsyncAttrs, DeclarativeBase):
    pass

class DiceString(Base):
    __tablename__="dice_strings"

    discord_id: Mapped[int] = mapped_column(primary_key=True)
    dice_id: Mapped[str] = mapped_column(String(1), primary_key=True)
    dice_str: Mapped[str] = mapped_column(String(64)) #Might not matter because of how SQLITE works

engine = create_async_engine("sqlite+aiosqlite:///carbuncle.sqlite3", echo=True)

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

asyncio.run(init_db())

Session = async_sessionmaker(engine)