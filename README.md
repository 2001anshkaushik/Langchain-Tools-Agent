# LangChain Tools Agent 📖

A small terminal-based AI agent built with LangChain and a few simple tools. This project was created to demonstrate how an agent can call tools (web search, local calculations, and a mock stock lookup) while keeping a short conversation history.

## Features ⚙️

- Web Search (limited results)
- Math calculations via a local tool
- Mock stock/ticker information
- Simple conversation memory per session

## Quick setup 📋

1. Clone or download the repository.
2. Create a Python virtual environment:

   `python -m venv venv`

3. Activate the environment:

   PowerShell (Windows)
   
   `.\venv\Scripts\Activate.ps1`

5. Install dependencies:

   `pip install -r requirements.txt`


6. Copy `.env.example` to `.env` and add your API keys (if you want to use the web search tool).

## How to Run ▶️

Run the agent from the project root:

    python main.py

## Example Interaction 💬


You: What is 123 * 45?

Agent: 5535

You: What is the latest news about NASA?

Agent: NASA announced its newest class of astronaut candidates on Sept. 22, 2025, at the agency’s Johnson Space Center in Houston.

You: What's the ticker info for GOOG?

Agent: The current price of Google (GOOG) is 200.

You: Who is the CEO of Tesla?

Agent: The CEO of Tesla is Elon Musk.

You: What company did he found before that?

Agent: Elon Musk founded SpaceX in 2002.
