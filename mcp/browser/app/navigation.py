"""Navigation functions for browser automation."""

from playwright.sync_api import Page, Response
from typing import Optional, Dict, Any


def navigate_to_url(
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
        extra_http_headers = headers if headers else None
        response = page.goto(url, wait_until=wait_until, extra_http_headers=extra_http_headers)
        return response
    except Exception as e:
        if retry_on_detached and "detached" in str(e).lower():
            # Get a new page from the same context and retry
            context = page.context
            new_page = context.new_page()
            try:
                extra_http_headers = headers if headers else None
                response = new_page.goto(url, wait_until=wait_until, extra_http_headers=extra_http_headers)
                return response
            except Exception as retry_error:
                raise retry_error from e
        raise


def get_page_title(page: Page) -> str:
    """
    Get the title of the current page.
    
    Args:
        page: Page instance
        
    Returns:
        Page title
    """
    return page.title()


def get_page_html(page: Page) -> str:
    """
    Get the raw HTML content of the current page.
    
    Args:
        page: Page instance
        
    Returns:
        Raw HTML content as string
    """
    return page.content()


def get_response_headers(response: Response) -> Dict[str, str]:
    """
    Get headers from a response object.
    
    Args:
        response: Response object from navigation
        
    Returns:
        Dictionary of response headers
    """
    return response.headers if response else {}

