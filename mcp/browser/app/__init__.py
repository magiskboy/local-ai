"""Browser automation app module."""

from app.browser import connect_browser, get_or_create_page
from app.navigation import navigate_to_url

__all__ = ["connect_browser", "get_or_create_page", "navigate_to_url"]

