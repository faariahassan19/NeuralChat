# NeuralChat — LLM-Powered WebSocket Chatbot

A real-time AI chat application built with Python WebSockets and Claude (Anthropic API) on the backend, and plain HTML/CSS/JS on the frontend.

## Project Structure

```
neuralchat/
├── server.py         # Python WebSocket server (uses Anthropic API)
├── login.html        # Login page
├── chat.html         # Chat interface
├── requirements.txt  # Python dependencies
└── README.md
```

## Features

- 🤖 Real LLM responses powered by Claude (Anthropic)
- 💬 Persistent conversation history per session
- 🔌 Real-time WebSocket communication
- 🔐 Simple login/auth guard (session-based)
- 🔄 Auto-reconnect if server drops
- ⌨️ Typing indicator while AI responds
- 📱 Responsive, modern dark UI

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Set your Anthropic API key

Get your API key from [console.anthropic.com](https://console.anthropic.com).

**Mac/Linux:**
```bash
export ANTHROPIC_API_KEY=your_api_key_here
```

**Windows (Command Prompt):**
```cmd
set ANTHROPIC_API_KEY=your_api_key_here
```

**Windows (PowerShell):**
```powershell
$env:ANTHROPIC_API_KEY="your_api_key_here"
```

### 3. Start the server

```bash
python server.py
```

You should see:
```
LLM Chat Server running on ws://localhost:12000
```

### 4. Open the app

Open `login.html` in your browser.

**Demo credentials:**
- Username: `admin` · Password: `1234`
- Username: `faaria` · Password: `12345`

## How It Works

1. User logs in via `login.html` → credentials stored in `sessionStorage`
2. `chat.html` checks `sessionStorage` — redirects to login if not authenticated
3. Frontend connects to the Python WebSocket server via `ws://localhost:12000`
4. Each message is sent as JSON: `{ "message": "..." }`
5. Server maintains per-client conversation history and calls the Anthropic API
6. Response is sent back as JSON: `{ "type": "message", "content": "..." }`

## Customisation

- **Change the AI personality**: Edit `SYSTEM_PROMPT` in `server.py`
- **Add more credentials**: Add entries to the `VALID_CREDENTIALS` array in `login.html`
- **Change the model**: Update the `model` field in `server.py` (e.g. `claude-haiku-4-5-20251001` for faster/cheaper responses)
- **Conversation memory**: Adjust `max_tokens` and the history window (currently last 20 messages) in `server.py`

## Notes

- This is a demo project. In production, move credential validation to the server side.
- The WebSocket server runs on `localhost` — to deploy publicly, update the `WS_URL` in `chat.html` and bind the server to `0.0.0.0`.
