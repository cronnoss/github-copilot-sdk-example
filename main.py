from copilot import CopilotClient
import asyncio

async def main():

    # Enable the built-in workspace tool
    client = CopilotClient()
    await client.start()

    # Create a persistent session
    session = await client.create_session()

    print("Ask anything about your local folder!")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            break

        response = await session.send_and_wait({"prompt": user_input})
        print("Copilot:", response.data.content)

asyncio.run(main())
