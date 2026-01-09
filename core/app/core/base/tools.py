from langchain_mcp_adapters.client import StreamableHttpConnection


weather = StreamableHttpConnection(
    transport='streamable_http',
    url='http://mcp-weather:8000/mcp',
)

