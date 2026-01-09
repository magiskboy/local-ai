import os
from typing import Any, Callable, Optional


def _getenv(key: str, required: bool, fallback: Optional[Any]=None) -> str:
    value = os.getenv(key)
    if required:
        if not value:
            raise RuntimeError(f'{key} must be set')
        else:
            return value

    return value if value is not None else fallback #type:ignore


def _parse(value: str | None, func: Callable, strict: Optional[bool] = True, fallback: Optional[Any] = None):
    try:
        return func(value)
    except Exception as e:
        if strict:
            raise e
        else:
            return fallback


LLM_GATEWAY_URL = _getenv("LLM_GATEWAY_URL", True)
LLM_API_KEY = _getenv('LLM_API_KEY', True)

PG_HOST = _getenv('PG_HOST', True)
PG_PORT = _getenv('PG_PORT', False, '5432')
PG_USER = _getenv('PG_USER', True)
PG_PASS = _getenv('PG_PASS', True)
PG_STORE_DB = _getenv('PG_STORE_DB', False, 'localai')
PG_UI_DB = _getenv('PG_UI_DB', False, 'ui')

LLM_1_NAME: str = _getenv('LLM_1_NAME', True)
LLM_2_NAME = _getenv('LLM_2_NAME', True)
EMBEDDING_NAME = _getenv('EMBEDDING_NAME', True)
EMBEDDING_SIZE: int = _parse(_getenv('EMBEDDING_SIZE', True), int, False, 768) #type:ignore

