from copilot import CopilotClient
import asyncio

# Entry point for the Copilot CLI session
async def main():

    # Enable the built-in workspace tool by creating a CopilotClient instance
    client = CopilotClient()
    await client.start()

    # Create a persistent session for user interaction
    session = await client.create_session()

    print("Ask anything about your local folder!")

    # Main loop to handle user input and Copilot responses
    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() in {"exit", "quit"}:
                print("Exiting Copilot session.")
                break
            # Send user prompt to Copilot and print the response
            response = await session.send_and_wait({"prompt": user_input})
            print(f"Copilot: {response.data.content}")
        except (KeyboardInterrupt, EOFError):
            print("\nExiting Copilot session.")
            break

# Run the main async function
asyncio.run(main())
