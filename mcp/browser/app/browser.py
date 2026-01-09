"""Browser connection and page management."""

from playwright.sync_api import Browser, BrowserContext, Page, Playwright
from typing import Optional


def connect_browser(playwright: Playwright, cdp_url: str = "ws://localhost:9222") -> Browser:
    """
    Connect to an existing browser via CDP (Chrome DevTools Protocol).
    
    Args:
        playwright: Playwright instance (from sync_playwright context manager)
        cdp_url: WebSocket URL for CDP connection (default: ws://localhost:9222)
        
    Returns:
        Browser instance connected via CDP
    """
    return playwright.chromium.connect_over_cdp(cdp_url)


def get_or_create_page(
    context: BrowserContext, 
    prefer_new: bool = True
) -> Page:
    """
    Get an existing page from context or create a new one.
    
    Args:
        context: Browser context to get/create page from
        prefer_new: If True, always create a new page (recommended for CDP connections)
                    If False, reuse existing page if available
        
    Returns:
        Page instance
    """
    if prefer_new or not context.pages:
        return context.new_page()
    return context.pages[0]


def get_default_context(browser: Browser) -> BrowserContext:
    """
    Get the default context from browser.
    
    Args:
        browser: Browser instance
        
    Returns:
        Default browser context
    """
    if not browser.contexts:
        return browser.new_context()
    return browser.contexts[0]

