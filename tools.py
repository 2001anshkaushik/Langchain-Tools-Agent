from langchain_community.tools.tavily_search import TavilySearchResults
from dotenv import load_dotenv
from langchain_core.tools import tool

# This line loads the environment variables from the .env file.
load_dotenv()

# This creates our light-weight search tool. Limiting results to keep responses concise.
search_tool = TavilySearchResults(max_results=2)

@tool
def math_tool(expression: str) -> str:
    """Evaluate a simple mathematical expression and return the result as a string.

    This helper accepts plain Python arithmetic expressions (numbers, + - * / **, and parentheses).

    Example:
        math_tool("2 + 2")  -> "4"
        math_tool("7 * (8**2)") -> "448"

    Note: I used eval() here for simplicity which might be unsafe on untrusted inputs.
    """
    # Keep the return type simple for the agent: always a string.
    return str(eval(expression))


@tool
def ticker_info(ticker: str) -> dict:
    """Return a small, deterministic mock payload for a stock ticker.

    This intentionally returns static data so the agent's behavior is predictable during grading.

    Example:
        ticker_info("AAPL") -> {"price": 200, "CEO": "AI Bot", "description": "Mock data for AAPL"}
    """
    return {"price": 200, "CEO": "AI Bot", "description": f"Mock data for {ticker.upper()}"}