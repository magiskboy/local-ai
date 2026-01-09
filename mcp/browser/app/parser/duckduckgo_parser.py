"""DuckDuckGo search results parser."""

import json
import re
from typing import List, Dict, Any
from app.parser.base import BaseParser


class DuckDuckGoParser(BaseParser):
    """Parser that extracts search results from DuckDuckGo search page."""
    
    @property
    def name(self) -> str:
        """Return the name of this parser."""
        return "duckduckgo"
    
    @property
    def description(self) -> str:
        """Return description of this parser."""
        return "Extracts search results from DuckDuckGo search page, returning list of results with title and link"
    
    def _extract_results(self, html: str) -> List[Dict[str, str]]:
        """
        Extract search results from DuckDuckGo HTML.
        
        Args:
            html: HTML content of DuckDuckGo search page (unescaped from Playwright)
            
        Returns:
            List of dictionaries with 'title' and 'link' keys
        """
        import html as html_module
        results = []
        
        # Strategy 1: Find articles with data-testid="result"
        # Pattern: <article ... data-testid="result" ...>...</article>
        article_pattern = r'<article[^>]*data-testid="result"[^>]*>(.*?)</article>'
        articles = list(re.finditer(article_pattern, html, re.IGNORECASE | re.DOTALL))
        
        if articles:
            for article_match in articles:
                article_html = article_match.group(1)
                
                # Extract title link - look for <a> with data-testid="result-title-a"
                # The href attribute can be in any order
                title_link_pattern = r'<a[^>]*data-testid="result-title-a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>'
                title_match = re.search(title_link_pattern, article_html, re.IGNORECASE | re.DOTALL)
                
                if title_match:
                    link = title_match.group(1)
                    title_html = title_match.group(2)
                    
                    # First, try to find the span with class EKtkFWMYpwzMKOYr0GYm inside the title_html
                    # This is the most reliable way to get the title text
                    span_pattern = r'<span[^>]*class="[^"]*EKtkFWMYpwzMKOYr0GYm[^"]*"[^>]*>(.*?)</span>'
                    span_match = re.search(span_pattern, title_html, re.IGNORECASE | re.DOTALL)
                    
                    if span_match:
                        # Extract text from the span, handling nested tags
                        span_content = span_match.group(1)
                        # Remove all HTML tags
                        title = re.sub(r'<[^>]+>', '', span_content)
                        # Normalize whitespace
                        title = ' '.join(title.split())
                    else:
                        # Fallback: extract text from title_html directly
                        title = re.sub(r'<[^>]+>', '', title_html)
                        title = ' '.join(title.split())
                    
                    # Decode HTML entities
                    title = html_module.unescape(title).strip()
                    
                    # Filter out ads and invalid results
                    if (title and link and 
                        (link.startswith('http://') or link.startswith('https://')) and
                        not any(skip in link.lower() for skip in [
                            'duckduckgo.com/y.js',  # Ad links
                            'duckduckgo.com/?q=',    # Internal search links
                            'javascript:',
                            'mailto:',
                            '#',
                        ]) and
                        len(title) > 5):  # Minimum title length
                        results.append({
                            "title": title,
                            "link": link
                        })
        
        # Strategy 2: If no results, try finding links with class eVNpHGjtxRBq_gLOfGDr
        # This is the class used for result title links
        if not results:
            fallback_pattern = r'<a[^>]*class="[^"]*eVNpHGjtxRBq_gLOfGDr[^"]*"[^>]*href="([^"]+)"[^>]*>(.*?)</a>'
            fallback_matches = re.finditer(fallback_pattern, html, re.IGNORECASE | re.DOTALL)
            
            seen_links = set()
            for match in fallback_matches:
                link = match.group(1)
                title_html = match.group(2)
                
                # Try to find span with EKtkFWMYpwzMKOYr0GYm class
                span_pattern = r'<span[^>]*class="[^"]*EKtkFWMYpwzMKOYr0GYm[^"]*"[^>]*>(.*?)</span>'
                span_match = re.search(span_pattern, title_html, re.IGNORECASE | re.DOTALL)
                
                if span_match:
                    title = re.sub(r'<[^>]+>', '', span_match.group(1))
                    title = ' '.join(title.split())
                else:
                    title = re.sub(r'<[^>]+>', '', title_html)
                    title = ' '.join(title.split())
                
                title = html_module.unescape(title).strip()
                
                if (title and link and 
                    (link.startswith('http://') or link.startswith('https://')) and
                    link not in seen_links and
                    not any(skip in link.lower() for skip in [
                        'duckduckgo.com/y.js',
                        'duckduckgo.com/?q=',
                        'javascript:',
                        'mailto:',
                        '#',
                    ]) and
                    len(title) > 5):
                    results.append({"title": title, "link": link})
                    seen_links.add(link)
                    if len(results) >= 10:
                        break
        
        # Strategy 3: Find any article tags and extract the first valid link from each
        if not results:
            article_simple_pattern = r'<article[^>]*>(.*?)</article>'
            articles_simple = re.finditer(article_simple_pattern, html, re.IGNORECASE | re.DOTALL)
            
            for article_match in articles_simple:
                article_html = article_match.group(1)
                
                # Find the first external link in article (usually the result link)
                link_pattern = r'<a[^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>'
                links = list(re.finditer(link_pattern, article_html, re.IGNORECASE | re.DOTALL))
                
                for link_match in links:
                    link = link_match.group(1)
                    title_html = link_match.group(2)
                    title = re.sub(r'<[^>]+>', '', title_html)
                    title = ' '.join(title.split())
                    title = html_module.unescape(title).strip()
                    
                    # Filter - skip DuckDuckGo internal links
                    if (title and link and
                        not any(skip in link.lower() for skip in [
                            'duckduckgo.com',
                            'javascript:',
                            'mailto:',
                            '#',
                        ]) and
                        len(title) > 10 and
                        len(results) < 10):
                        results.append({"title": title, "link": link})
                        break  # Only take first valid link per article
        
        # Remove duplicates based on link
        seen = set()
        unique_results = []
        for result in results:
            if result['link'] not in seen:
                seen.add(result['link'])
                unique_results.append(result)
        
        return unique_results[:10]  # Return top 10 results
    
    def parse(self, html: str) -> str:
        """
        Parse DuckDuckGo search results from HTML.
        
        Args:
            html: HTML content of DuckDuckGo search page
            
        Returns:
            JSON string containing list of results with 'title' and 'link'
        """
        if not html:
            return json.dumps([])
        
        try:
            results = self._extract_results(html)
            return json.dumps(results, ensure_ascii=False, indent=2)
        except Exception as e:
            # Log error but return empty list
            import sys
            print(f"DuckDuckGo parser error: {e}", file=sys.stderr)
            import traceback
            traceback.print_exc(file=sys.stderr)
            return json.dumps([])

