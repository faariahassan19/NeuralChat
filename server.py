import asyncio
import json
import os
import websockets
from google import genai

PORT = 12000

# --- API KEY SAFETY CHECK ---
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise RuntimeError("GOOGLE_API_KEY is not set")

client = genai.Client(api_key=api_key)

# lightweight session memory (optional, safe)
client_histories = {}

SYSTEM_PROMPT = (
    "You are a helpful, concise AI assistant. "
    "Respond clearly and practically."
)

async def get_llm_response(user_message: str) -> str:
    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash-002",
            contents=f"{SYSTEM_PROMPT}\n\nUser: {user_message}"
        )
        return response.text

    except Exception as e:
        return f"LLM error: {str(e)}"


async def handle_connection(websocket):
    websocket_id = id(websocket)
    print(f"Client connected: {websocket_id}")

    try:
        async for raw_message in websocket:
            try:
                data = json.loads(raw_message)
                user_message = data.get("message", "").strip()

                if not user_message:
                    continue

                print(f"[{websocket_id}] User: {user_message}")

                reply = await get_llm_response(user_message)

                await websocket.send(json.dumps({
                    "type": "message",
                    "content": reply
                }))

            except json.JSONDecodeError:
                await websocket.send(json.dumps({
                    "type": "error",
                    "content": "Invalid JSON format"
                }))

            except Exception as e:
                print("Handler error:", e)

                await websocket.send(json.dumps({
                    "type": "error",
                    "content": "Internal server error"
                }))

    except websockets.ConnectionClosed:
        print(f"Client disconnected: {websocket_id}")


async def main():
    print(f"Server running on ws://localhost:{PORT}")

    async with websockets.serve(handle_connection, "localhost", PORT):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())