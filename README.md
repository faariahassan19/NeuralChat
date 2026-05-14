# NeuralChat 🤖⚡

NeuralChat is a real-time AI chatbot system built with Python WebSockets and Google Gemini API. It demonstrates how modern conversational AI systems can be engineered using lightweight asynchronous backend architecture.

---

## 🚀 Key Features

- Real-time bidirectional communication using WebSockets  
- Integration with Google Gemini (1.5 Flash)  
- Async Python backend for high responsiveness  
- Multi-client session handling  
- Minimal, extensible architecture for scaling  

---

## 🧠 System Architecture

Client ↔ WebSocket Server ↔ Gemini API

- The client sends messages via WebSocket
- The server processes requests asynchronously
- Google Gemini generates intelligent responses
- Responses are returned in real time

---

## 🛠 Tech Stack

- Python 3.x  
- asyncio  
- websockets  
- google-genai SDK  

---

## 📦 Installation

Install dependencies:
pip install websockets google-genai

Set your API key:
export GOOGLE_API_KEY="your_api_key_here"

---

## ▶️ Running the Project

### Start the server
python server.py

Server runs at:
ws://localhost:12000

---

### Run the client
python client.py

---

## 💬 Example Interaction

Client:
Hello

AI:
Hello! How can I assist you today?
---

## 👩‍💻 Author

Built by Faria  
AI Engineer | Systems Builder 
