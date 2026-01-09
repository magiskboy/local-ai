"""Text parser for converting HTML to plain text."""

import re
from html.parser import HTMLParser
from typing import Optional
from app.parser.base import BaseParser


class HTMLTextParser(HTMLParser):
    """HTML parser that extracts text content."""
    
    def __init__(self):
        super().__init__()
        self.text_parts = []
        self.skip_tags = {'script', 'style', 'meta', 'head', 'title'}
        self.current_tag = None
        
    def handle_starttag(self, tag, attrs):
        """Handle start tags."""
        self.current_tag = tag.lower()
        # Add line breaks for block elements
        if tag.lower() in {'p', 'div', 'br', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'tr'}:
            if self.text_parts and self.text_parts[-1] and not self.text_parts[-1].endswith('\n'):
                self.text_parts.append('\n')
    
    def handle_endtag(self, tag):
        """Handle end tags."""
        tag_lower = tag.lower()
        # Add line breaks after block elements
        if tag_lower in {'p', 'div', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'tr', 'td'}:
            if self.text_parts and self.text_parts[-1] and not self.text_parts[-1].endswith('\n'):
                self.text_parts.append('\n')
        self.current_tag = None
    
    def handle_data(self, data):
        """Handle text data."""
        if self.current_tag not in self.skip_tags:
            # Clean up whitespace but preserve structure
            cleaned = data.strip()
            if cleaned:
                self.text_parts.append(cleaned)
    
    def get_text(self) -> str:
        """Get the extracted text."""
        text = ' '.join(self.text_parts)
        # Clean up multiple spaces and newlines
        text = re.sub(r' +', ' ', text)
        text = re.sub(r'\n\s*\n+', '\n\n', text)
        return text.strip()


class TextParser(BaseParser):
    """Parser that extracts plain text from HTML."""
    
    @property
    def name(self) -> str:
        """Return the name of this parser."""
        return "text"
    
    @property
    def description(self) -> str:
        """Return description of this parser."""
        return "Extracts plain text content from HTML, removing all tags and formatting"
    
    def parse(self, html: str) -> str:
        """
        Parse HTML content and extract plain text.
        
        Args:
            html: HTML content as string
            
        Returns:
            Plain text content extracted from HTML
        """
        if not html:
            return ""
        
        parser = HTMLTextParser()
        try:
            parser.feed(html)
            return parser.get_text()
        except Exception as e:
            # Fallback: simple regex-based extraction if parser fails
            # Remove script and style content
            text = re.sub(r'<script[^>]*>.*?</script>', '', html, flags=re.DOTALL | re.IGNORECASE)
            text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.DOTALL | re.IGNORECASE)
            # Remove all HTML tags
            text = re.sub(r'<[^>]+>', '', text)
            # Decode HTML entities (basic ones)
            text = text.replace('&nbsp;', ' ')
            text = text.replace('&amp;', '&')
            text = text.replace('&lt;', '<')
            text = text.replace('&gt;', '>')
            text = text.replace('&quot;', '"')
            text = text.replace('&#39;', "'")
            # Clean up whitespace
            text = re.sub(r' +', ' ', text)
            text = re.sub(r'\n\s*\n+', '\n\n', text)
            return text.strip()


# Legacy function for backward compatibility
def parse_html_to_text(html: str) -> str:
    """
    Parse HTML content and extract plain text.
    
    Args:
        html: HTML content as string
        
    Returns:
        Plain text content extracted from HTML
    """
    parser = TextParser()
    return parser.parse(html)

