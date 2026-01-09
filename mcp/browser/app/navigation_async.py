"""Async navigation functions for browser automation."""

from playwright.async_api import Page, Response
from typing import Optional, Dict, Any


async def navigate_to_url(
    page: Page,
    url: str,
    wait_until: str = "domcontentloaded",
    retry_on_detached: bool = True,
    headers: Optional[Dict[str, str]] = None
) -> Optional[Response]:
    """
    Navigate to a URL with error handling for detached frames.
    
    Args:
        page: Page instance to navigate
        url: URL to navigate to
        wait_until: Wait condition (default: 'domcontentloaded')
        retry_on_detached: If True, retry with a new page if frame is detached
        headers: Optional dictionary of HTTP headers to send with the request
        
    Returns:
        Response object from navigation, or None if failed
    """
    try:
        # Set extra HTTP headers if provided (must be done before goto)
        if headers:
            await page.set_extra_http_headers(headers)
        
        response = await page.goto(url, wait_until=wait_until)
        return response
    except Exception as e:
        if retry_on_detached and "detached" in str(e).lower():
            # Get a new page from the same context and retry
            context = page.context
            new_page = await context.new_page()
            try:
                # Set extra HTTP headers if provided
                if headers:
                    await new_page.set_extra_http_headers(headers)
                
                response = await new_page.goto(url, wait_until=wait_until)
                return response
            except Exception as retry_error:
                raise retry_error from e
        raise


async def get_page_title(page: Page) -> str:
    """
    Get the title of the current page.
    
    Args:
        page: Page instance
        
    Returns:
        Page title
    """
    return await page.title()


async def get_page_html(page: Page) -> str:
    """
    Get the raw HTML content of the current page.
    
    Args:
        page: Page instance
        
    Returns:
        Raw HTML content as string
    """
    return await page.content()


def get_response_headers(response: Response) -> Dict[str, str]:
    """
    Get headers from a response object.
    
    Args:
        response: Response object from navigation
        
    Returns:
        Dictionary of response headers
    """
    return response.headers if response else {}

