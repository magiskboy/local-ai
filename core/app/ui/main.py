"""OAuth authentication handlers."""

from typing import Optional

import chainlit as cl
from chainlit.data.sql_alchemy import SQLAlchemyDataLayer

from app import settings
from app.core.base import memory
from app.ui.chat import (
    on_chat_resume,
    on_message,
    on_chat_start,
)


@cl.on_app_startup
async def on_app_startup():
    await memory.get_or_create()


@cl.oauth_callback
async def oauth_callback(
    provider_id: str,
    token: str,
    raw_user_data: dict[str, str],
    default_user: cl.User,
) -> Optional[cl.User]:
    """
    Handle OAuth callback.

    Args:
        provider_id: The OAuth provider identifier.
        token: The OAuth token.
        raw_user_data: Raw user data from the OAuth provider.
        default_user: The default Chainlit user object.

    Returns:
        The authenticated user object, or None if authentication fails.
    """
    # For now, return the default user
    # This can be extended to implement custom authentication logic
    return default_user


@cl.data_layer
def get_data_layer() -> SQLAlchemyDataLayer:
    """
    Get the SQLAlchemy data layer for Chainlit.

    Returns:
        Configured SQLAlchemyDataLayer instance.
    """
    return SQLAlchemyDataLayer(conninfo=f'postgresql+asyncpg://{settings.PG_USER}:{settings.PG_PASS}@{settings.PG_HOST}:{settings.PG_PORT}/{settings.PG_UI_DB}')
