import os

from dotenv import load_dotenv
from langchain_community.chat_models.openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.agents import create_openai_tools_agent, AgentExecutor
from langchain.memory import ChatMessageHistory

load_dotenv()

# Local tools (search, math, ticker) are defined in tools.py
from tools import search_tool, math_tool, ticker_info


# --- Tools and LLM setup -------------------------------------------------
tools = [search_tool, math_tool, ticker_info]

# Set up the LLM, pointing it to OpenRouter
llm = ChatOpenAI(
    model="mistralai/mistral-nemo",
    temperature=0,
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)


# --- Prompt engineering --------------------------------------------------
# agent_scratchpad stores intermediate tool calls and notes for the current turn. 
# It's required by the agent framework so the model can reference past tool usage during a turn.
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        (
            "You are a helpful assistant. Your primary job is to answer the user's direct question. "
            "Use your tools to find the information needed to answer the question. "
            "Once you have the answer, present it in a single, complete sentence and then you are finished. "
            "Do not perform any extra calculations or look up any extra information that was not explicitly asked for."
        ),
    ),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])


# --- Agent and executor --------------------------------------------------
agent = create_openai_tools_agent(llm, tools, prompt)

# Wrap the agent and tools into a callable executor (no verbose logging).
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=False)


# --- Simple in-memory session store -------------------------------------
# This keeps a ChatMessageHistory per session id. 
_memory_store: dict[str, ChatMessageHistory] = {}


def get_session_history(session_id: str) -> ChatMessageHistory:
    if session_id not in _memory_store:
        _memory_store[session_id] = ChatMessageHistory()
    return _memory_store[session_id]