from psycopg.connection_async import AsyncConnection
from psycopg.rows import dict_row
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from langgraph.store.postgres.aio import AsyncPostgresStore

from app import settings


pg_uri = f'postgresql://{settings.PG_USER}:{settings.PG_PASS}@{settings.PG_HOST}:{settings.PG_PORT}/{settings.PG_STORE_DB}?sslmode=disable'
checkpointer: AsyncPostgresSaver
store: AsyncPostgresStore

async def get_or_create():
    conn = await AsyncConnection.connect(pg_uri, row_factory=dict_row, autocommit=True)  # type:ignore
    checkpointer = AsyncPostgresSaver(conn)  # type:ignore
    store = AsyncPostgresStore(conn=conn)  # type:ignore
    await checkpointer.setup()
    await store.setup()
    return checkpointer, store
