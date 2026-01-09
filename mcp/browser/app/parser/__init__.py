"""Parser module for converting HTML to different formats."""

from app.parser.base import BaseParser, ParserRegistry
from app.parser.html_parser import HTMLParser
from app.parser.text_parser import TextParser, parse_html_to_text
from app.parser.duckduckgo_parser import DuckDuckGoParser

# Register built-in parsers
ParserRegistry.register(HTMLParser)
ParserRegistry.register(TextParser)
ParserRegistry.register(DuckDuckGoParser)

__all__ = [
    "BaseParser",
    "ParserRegistry",
    "HTMLParser",
    "TextParser",
    "DuckDuckGoParser",
    "parse_html_to_text",
]

