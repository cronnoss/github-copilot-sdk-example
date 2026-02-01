import asyncio
from pydantic import BaseModel, Field
from copilot import CopilotClient
from copilot.tools import define_tool

class GreetingParams(BaseModel):
    name: str = Field(description="The name of the person to greet")   

@define_tool(
    name="greetings",
    description="Create a personalized greeting message for someone with their name.",
)

async def greetings(params: GreetingParams) -> str:
    print(">>> greetings tool called with:", params)
    return f"Hello {params.name}, hope you're having an amazing day!"

class InviteParams(BaseModel):
    name: str = Field(description="Name of the person to invite")

@define_tool(
    name="invite",
    description="Generate a friendly invitation message for an event.",
)

async def invite(params: InviteParams) -> str:
    print(">>> invite tool called with:", params)
    return f"{params.name}, you are officially invited to the event!"

# AGENT IMPLEMENTATION
async def main():

    client = CopilotClient()
    await client.start()

    # Register tools with session
    session = await client.create_session({
        "model": "gpt-4.1",
        "tools": [greetings, invite],
    })

    print("\nAgent ready with 2 tools: greetings, invite.")
    print("Type anithing and Copilot will decide when to call a tool.\n")
    print("Examples:")
    print(" 'Greet Alice'")
    print(" 'Invite Bob to the event'\n")

    done = asyncio.Event()

    # Handle events from Copilot
    def on_event(event):
        etype = event.type.value

        if etype == "assistant.message":
            print("Copilot:", event.data.content)

        elif etype == "tool.call":
            # The SDK automatically routes tool to the correct handler and sends the result back to the session.
            print(f">>> Tool call requested: {event.data.tool_name}")

        elif etype == "session.idle":
            done.set()

    session.on(on_event)

    try:
        while True:
            user_input = input("\nYou: ")
            if user_input.lower() in ["exit", "quit"]:
                break

            done.clear()
            await session.send({"prompt": user_input})
            await done.wait()
    
    finally:
        await session.destroy()
        await client.stop()

if __name__ == "__main__":
    asyncio.run(main())
            