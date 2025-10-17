from langchain_core.runnables.history import RunnableWithMessageHistory
from agent import agent_executor, get_session_history


def main() -> None:
    session_id = "my-test-session"

    # Wrap the executor to automatically handle message history
    agent_with_history = RunnableWithMessageHistory(
        agent_executor,
        get_session_history,
        input_messages_key="input",
        history_messages_key="chat_history",
    )

    print("\nWelcome to my LangChain Agent! Type 'exit' or 'quit' to end the chat.\n")

    while True:
        user_input = input("\nYou: ")
        if user_input.strip().lower() in {"exit", "quit"}:
            print("Thanks for trying the agent — goodbye.")
            break

        # Invoke the agent; the runnable takes care of history management.
        response = agent_with_history.invoke(
            {"input": user_input},
            config={"configurable": {"session_id": session_id}},
        )

        # The runnable returns a mapping with the agent's final output.
        print(f"Agent: {response['output']}")


if __name__ == "__main__":
    main()