from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

from app.core.base import llms
from app.core.base import tools
from app.core.base import memory


async def create():
    clients = MultiServerMCPClient({
        'weather': tools.weather,
    })
    _tools = await clients.get_tools()
    checkpointer, store = await memory.get_or_create()
    agent = create_agent(
        model=llms.model_1,
        tools=_tools,
        checkpointer=checkpointer,
        store=store,
    )

    return agent

