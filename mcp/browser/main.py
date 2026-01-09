"""MCP server for browser automation."""

import os
import json
from typing import Optional, Dict, Any, Literal
from playwright.async_api import async_playwright

from fastmcp import FastMCP
from app.browser_async import connect_browser, get_default_context, get_or_create_page
from app.navigation_async import navigate_to_url, get_page_html, get_response_headers
from app.parser import ParserRegistry

# Get CDP URL from environment variable or use default
CDP_URL = os.getenv("CDP_URL", "ws://localhost:9222")

# Create MCP server instance
mcp = FastMCP("Browser Automation Server")

# Get available parser names for type hinting
_parser_names = ParserRegistry.get_parser_names()
# Create Literal type - use str for now, validation happens at runtime
ParserType = str  # Will be validated by ParserRegistry.parse()


@mcp.tool
async def visit_webpage(
    url: str,
    headers: Optional[Dict[str, str]] = None,
    include_headers: bool = False,
    parser: ParserType = "html"  # type: ignore
) -> Dict[str, Any]:
    """
    Visit a webpage and return its content.
    
    Args:
        url: The URL of the webpage to visit
        headers: Optional dictionary of HTTP headers to send with the request
        include_headers: If True, include response headers in the result (default: False)
        parser: Parser to use for content extraction. Available parsers: """ + ", ".join([f'"{p}"' for p in _parser_names]) + """
        
    Returns:
        Dictionary containing:
        - content: Content of the webpage (format depends on parser)
        - content_type: Type of content (parser name)
        - headers: Response headers (only if include_headers is True)
    """
    async with async_playwright() as playwright:
        # Connect to browser via CDP
        browser = await connect_browser(playwright, CDP_URL)
        
        try:
            # Get default context
            context = await get_default_context(browser)
            
            # Get or create a page (prefer new page for CDP connections)
            page = await get_or_create_page(context, prefer_new=True)
            
            # Navigate to URL with optional headers
            response = await navigate_to_url(
                page,
                url,
                wait_until='domcontentloaded',
                headers=headers
            )
            
            if not response:
                raise Exception("Failed to navigate to URL")
            
            # Get HTML content
            html_content = await get_page_html(page)
            
            # Parse content using registry
            try:
                parsed_content = ParserRegistry.parse(parser, html_content)
                
                # For structured parsers (like duckduckgo), try to parse JSON
                if parser == "duckduckgo":
                    try:
                        parsed_content = json.loads(parsed_content)
                    except json.JSONDecodeError:
                        pass  # Keep as string if not valid JSON
                
                content = parsed_content
            except ValueError as e:
                raise Exception(f"Parser error: {str(e)}") from e
            
            # Build result
            result: Dict[str, Any] = {
                "content": content,
                "content_type": parser
            }
            
            # Include headers if requested
            if include_headers:
                result["headers"] = get_response_headers(response)
            
            return result
            
        except Exception as e:
            raise Exception(f"Error visiting webpage: {str(e)}") from e

