"""Base parser interface and registry."""

from abc import ABC, abstractmethod
from typing import Dict, Type, Optional


class BaseParser(ABC):
    """Base class for all HTML parsers."""
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Return the name/identifier of this parser."""
        pass
    
    @property
    @abstractmethod
    def description(self) -> str:
        """Return a description of what this parser does."""
        pass
    
    @abstractmethod
    def parse(self, html: str) -> str:
        """
        Parse HTML content and return processed content.
        
        Args:
            html: HTML content as string
            
        Returns:
            Processed content (format depends on parser implementation)
        """
        pass


class ParserRegistry:
    """Registry for managing HTML parsers."""
    
    _parsers: Dict[str, Type[BaseParser]] = {}
    _instances: Dict[str, BaseParser] = {}
    
    @classmethod
    def register(cls, parser_class: Type[BaseParser]) -> Type[BaseParser]:
        """
        Register a parser class.
        
        Args:
            parser_class: Parser class to register (must inherit from BaseParser)
            
        Returns:
            The parser class (for use as decorator)
        """
        instance = parser_class()
        cls._parsers[instance.name] = parser_class
        cls._instances[instance.name] = instance
        return parser_class
    
    @classmethod
    def get(cls, name: str) -> Optional[BaseParser]:
        """
        Get a parser instance by name.
        
        Args:
            name: Name of the parser
            
        Returns:
            Parser instance or None if not found
        """
        return cls._instances.get(name)
    
    @classmethod
    def list_parsers(cls) -> Dict[str, str]:
        """
        List all registered parsers with their descriptions.
        
        Returns:
            Dictionary mapping parser names to descriptions
        """
        return {
            name: instance.description
            for name, instance in cls._instances.items()
        }
    
    @classmethod
    def get_parser_names(cls) -> list[str]:
        """
        Get list of all registered parser names.
        
        Returns:
            List of parser names
        """
        return list(cls._parsers.keys())
    
    @classmethod
    def parse(cls, name: str, html: str) -> str:
        """
        Parse HTML using a registered parser.
        
        Args:
            name: Name of the parser to use
            html: HTML content to parse
            
        Returns:
            Parsed content
            
        Raises:
            ValueError: If parser not found
        """
        parser = cls.get(name)
        if parser is None:
            available = ", ".join(cls.get_parser_names())
            raise ValueError(
                f"Parser '{name}' not found. Available parsers: {available}"
            )
        return parser.parse(html)

