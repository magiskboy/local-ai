"""HTML parser - returns raw HTML (passthrough)."""

from app.parser.base import BaseParser


class HTMLParser(BaseParser):
    """Parser that returns raw HTML content without modification."""
    
    @property
    def name(self) -> str:
        """Return the name of this parser."""
        return "html"
    
    @property
    def description(self) -> str:
        """Return description of this parser."""
        return "Returns raw HTML content without any processing"
    
    def parse(self, html: str) -> str:
        """
        Return HTML content as-is.
        
        Args:
            html: HTML content as string
            
        Returns:
            Raw HTML content
        """
        return html

