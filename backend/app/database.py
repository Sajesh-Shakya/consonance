from collections.abc import AsyncGenerator
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from app.config import settings


class Base(DeclarativeBase):
    pass


def _normalize_asyncpg_url(url: str) -> str:
    """Translate libpq-style query params (sslmode, channel_binding) that
    managed Postgres dashboards (Neon, Supabase, Render) copy by default
    into what SQLAlchemy's asyncpg dialect actually understands. asyncpg
    doesn't accept `sslmode`/`channel_binding` as connect kwargs the way
    psycopg does; the equivalent for "require TLS" is `ssl=require`, and
    `channel_binding` has no asyncpg equivalent, so it's dropped.
    """
    parts = urlsplit(url)
    if "asyncpg" not in parts.scheme:
        return url

    query = dict(parse_qsl(parts.query))
    sslmode = query.pop("sslmode", None)
    query.pop("channel_binding", None)
    if sslmode and "ssl" not in query:
        query["ssl"] = sslmode

    return urlunsplit(parts._replace(query=urlencode(query)))


engine = create_async_engine(_normalize_asyncpg_url(settings.database_url), future=True)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with SessionLocal() as session:
        yield session
