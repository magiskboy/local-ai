import logging
import uuid

import chainlit as cl
from chainlit.types import ThreadDict
from langchain.agents import AgentState
from langchain_core.messages import AIMessage, ToolMessage
from langgraph.graph.state import CompiledStateGraph, RunnableConfig

from app.ui.constants import SessionKeys
from app.core.agents import simple


logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


@cl.on_chat_start
async def on_chat_start():
    """Handle chat start event."""

    session_id = str(uuid.uuid4())
    cl.user_session.set(SessionKeys.SESSION_ID, session_id)
    cl.user_session.set(SessionKeys.MESSAGES, [])

    agent = await simple.create()
    cl.user_session.set(SessionKeys.AGENT, agent)


@cl.on_chat_resume
async def on_chat_resume(thread: ThreadDict) -> None:
    """Handle chat resume event."""
    thread.get("id")
    agent = await simple.create()
    cl.user_session.set(SessionKeys.AGENT, agent)
    # load messages in the thread and use cl.Message(content).send to recover thread


@cl.step()
async def show_tool(tool: ToolMessage):
    step = cl.context.current_step
    if not step:
        return

    step.name = tool.name or 'Unknown'
    await step.stream_token(str(tool.content))
    await step.update()


@cl.on_message
async def on_message(message: cl.Message):
    """Handle incoming message event."""
    messages: list[cl.Message] = cl.user_session.get(SessionKeys.MESSAGES, []) #type:ignore
    session_id = cl.user_session.get(SessionKeys.SESSION_ID)
    messages.append(message)

    cl.user_session.set(SessionKeys.MESSAGES, messages)
    agent: CompiledStateGraph[AgentState] = cl.user_session.get(SessionKeys.AGENT) #type:ignore
    config: RunnableConfig = {
        'configurable': {
            'thread_id': session_id,
        }
    }
    stream = agent.astream(
        input={'messages': cl.chat_context.to_openai()},
        config=config,
        stream_mode='updates'
    )
    response = cl.Message(content='')
    async for chunk in stream:
        for step, data in chunk.items():
            print(f"step: {step}")
            print(f"content: {data['messages'][-1].content_blocks}")

            if step == 'model':
                m = data['messages'][-1]
                if isinstance(m, AIMessage) and m.content:
                    await response.stream_token(str(m.content))
                    await response.update()

            if step == 'tools':
                m = data['messages'][-1]
                if isinstance(m, ToolMessage):
                    await show_tool(m)

    return await response.send()

