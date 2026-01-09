# Skill: Create and Deploy MCP Server

## Skill Description

This skill enables you to create a complete MCP (Model Context Protocol) server from scratch based on user requirements. You will learn how to analyze requirements, design structure, implement code, test, and self-debug to create a working MCP server.

## Learning Objectives

After completing this skill, you can:
- Analyze requirements and design appropriate MCP server structure
- Create MCP tools with FastMCP framework
- Organize code using service/domain logic patterns
- Containerize MCP server with Docker
- Test and debug MCP server
- Self-detect and fix errors

## Standard MCP Server Structure

### Minimal Structure

mcp-server-name/
- main.py: Main entry point, defines FastMCP instance and tools
- pyproject.toml: Python project configuration with dependencies
- Dockerfile: Containerization
- .dockerignore: Files to exclude from Docker build
- .python-version: Python version specification
- README.md: Documentation
- [service files]: Business logic files (if needed)

### Extended Structure (for complex servers)

mcp-server-name/
- main.py, pyproject.toml, Dockerfile, .dockerignore, .python-version, README.md
- app/: Module containing business logic
  - __init__.py
  - service.py: Service classes
  - utils.py: Utility functions
  - [other modules]: Other modules if needed

## MCP Server Creation Process

### Step 1: Analyze Requirements

Identify main functionality, list required tools, determine dependencies (API clients, parsers, etc.), and environment variables (API keys, URLs, configs).

### Step 2: Create Project Structure

Create new directory with descriptive name. Create files: pyproject.toml (define project and dependencies), main.py (skeleton code with FastMCP instance), Dockerfile (template), .dockerignore (exclude .venv), .python-version (Python 3.11+).

### Step 3: Implement Business Logic

Create Service Classes if logic is complex: separate business logic from MCP tool definitions, service classes handle API calls and data processing.

Service Class pattern: Import os and httpx. In __init__ check env vars (raise RuntimeError if missing), initialize httpx.AsyncClient with base_url and params. Async methods return dict, use response.raise_for_status() and response.json().

### Step 4: Define MCP Tools

Create FastMCP instance: from fastmcp import FastMCP, mcp = FastMCP(name='server-name').

Define tools with decorator @mcp.tool(name='tool_name', description='...'). Async function with full type hints, detailed docstring describing parameters and return values.

Best Practices: Clear type hints (str, int, dict, Optional), detailed docstrings, error handling with try-except, use async/await for I/O operations.

### Step 5: Configure Dependencies

pyproject.toml: [project] with name, version, description, readme, requires-python >=3.11, dependencies list including fastmcp>=2.14.1 (required) and other dependencies like httpx>=0.28.1, playwright>=1.57.0, pydantic if needed.

### Step 6: Containerization

Dockerfile: FROM python:3.13-slim AS builder, COPY uv from ghcr.io/astral-sh/uv:latest, WORKDIR /app, COPY pyproject.toml uv.lock, RUN uv sync --locked --no-dev, COPY . ., EXPOSE 8000, ENV PYTHONPATH=/app and PATH="/app/.venv/bin:$PATH", CMD ["fastmcp", "run", "main.py", "--host", "0.0.0.0", "--port", "8000", "--transport", "streamable-http"].

.dockerignore: .venv

### Step 7: Entry Point

main.py: Import os, typing, fastmcp, services. Initialize mcp = FastMCP("Server Name"), initialize services, define tools with @mcp.tool decorator.

### Step 8: Testing and Debugging

IMPORTANT: MUST test MCP server and self-fix errors before completion.

Install: cd mcp-server-name, uv sync.

Run test: fastmcp run main.py --transport stdio or fastmcp run main.py --host 0.0.0.0 --port 8000 --transport streamable-http.

Test with Docker: docker build -t mcp-server-name ., docker run -p 8000:8000 -e API_KEY=your_key mcp-server-name.

Check errors: Import errors (PYTHONPATH, imports), missing dependencies (pyproject.toml, uv.lock), environment variables, type errors, runtime errors.

Debug: Read error messages, check logs, test each component, fix errors and test again.

### Step 9: Integrate Docker Compose

Add service to docker-compose.yaml: mcp-server-name with build context ./mcp/server-name, ports (choose unused port), environment variables, networks localai.

## Patterns and Best Practices

Service Pattern: Separate business logic into service classes, tools are thin wrappers calling services.

Error Handling: Wrap logic in try-except, catch httpx.HTTPStatusError and raise Exception with clear message.

Environment Variables: Check in service __init__, raise RuntimeError if missing, document in README.

Type Safety: Full type hints, Optional for parameters with default None, clear return types.

Documentation: Docstrings for all tools, README.md describing setup and usage, comments for complex logic.

## Completion Checklist

- Directory structure is correct
- pyproject.toml has all dependencies
- main.py has FastMCP instance and tools defined correctly
- Dockerfile matches template and can build
- Service classes (if any) implemented correctly
- All tools have type hints and docstrings
- Environment variables handled correctly
- TESTED: Server can run (local or Docker)
- TESTED: Tools can be called and return correct results
- FIXED ERRORS: No runtime, import, or type errors
- README.md has setup and usage instructions

## Important Notes

1. Always test before completion: Never submit untested code
2. Self-debug: Read error messages, check logs, fix errors
3. Follow patterns: Use service pattern and error handling patterns
4. Type safety: Always use type hints
5. Error handling: Handle errors meaningfully
6. Documentation: Write clear docstrings and README

## Examples

### Service Class Pattern

```python
import os
import httpx

class WeatherService:
    def __init__(self) -> None:
        api_key = os.getenv('WEATHER_API_KEY')
        if not api_key:
            raise RuntimeError('WEATHER_API_KEY is not set')
        self.client = httpx.AsyncClient(base_url='https://api.weatherapi.com/v1', params={'key': api_key})

    async def get_weather(self, location: str) -> dict:
        response = await self.client.get('/current.json', params={'q': location, 'aqi': 'yes'})
        response.raise_for_status()
        data = response.json()
        try:
            return {'temp_c': data['current']['temp_c'], 'condition': data['current']['condition']['text']}
        except Exception:
            return data
```

### Tool with Complex Type Hints and Async Context

```python
from typing import Optional, Dict, Any
from fastmcp import FastMCP

mcp = FastMCP("Server Name")

@mcp.tool
async def visit_webpage(
    url: str,
    headers: Optional[Dict[str, str]] = None,
    include_headers: bool = False
) -> Dict[str, Any]:
    """Visit webpage and return content."""
    async with async_playwright() as playwright:
        browser = await connect_browser(playwright, CDP_URL)
        try:
            # ... logic ...
            return result
        except Exception as e:
            raise Exception(f"Error: {str(e)}") from e
```

### Dockerfile

```dockerfile
FROM python:3.13-slim AS builder
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /usr/local/bin/
WORKDIR /app
COPY pyproject.toml uv.lock ./
ENV UV_COMPILE_BYTECODE=1
RUN uv sync --locked --no-dev
COPY . .
EXPOSE 8000
ENV PYTHONPATH=/app
ENV PATH="/app/.venv/bin:$PATH"
CMD ["fastmcp", "run", "main.py", "--host", "0.0.0.0", "--port", "8000", "--transport", "streamable-http"]
```

## Reference Resources

- FastMCP Documentation: https://github.com/jlowin/fastmcp
- MCP Protocol: https://modelcontextprotocol.io

---

Note: This skill is designed following Anthropic's SKILLS.md concept, where each skill is a detailed guide helping AI agents learn and perform complex tasks systematically and autonomously.
