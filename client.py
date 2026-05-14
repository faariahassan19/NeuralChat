import asyncio
import websockets
import json

async def chat():
    uri = "ws://localhost:12000"

    async with websockets.connect(uri) as websocket:
        print("Connected to server")

        while True:
            msg = input("You: ").strip()

            if msg.lower() in ["exit", "quit"]:
                break

            await websocket.send(json.dumps({
                "message": msg
            }))

            response = await websocket.recv()
            data = json.loads(response)

            print("AI:", data.get("content"))

asyncio.run(chat())