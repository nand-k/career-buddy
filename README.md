# CareerBuddy 🤖💼

CareerBuddy is an AI-powered job assistant that helps users discover job opportunities, analyze listings, and receive career advice — all through a friendly chat interface.

![screenshot](./assets/screenshot.png) <!-- Optional: Add actual screenshot image -->

---

## ✨ Features

- 🧠 Chat-based interface powered by Gemini or ChatGPT
- 🔍 Intelligent job matching based on skills and preferences
- 📊 Insightful job analysis (e.g., salary trends, skill match)
- 📍 Human-readable responses (job title, company, location)
- 📂 Resume suggestions and interview preparation tips
- 🌐 Backend integrated with your custom MCP tool server
- 🛡️ CORS-enabled FastAPI backend

---

## 🛠️ Tech Stack

- **Frontend**: React, Axios
- **Backend**: FastAPI, Langchain, MCPClient, Gemini LLM
- **LLM Integration**: Google Generative AI (Gemini)
- **Deployment**: Docker (optional), Localhost dev setup

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/nand-k/career-buddy.git
cd CareerBuddy/chat-llm
```

### 2. MCP server Setup

```bash
cd server
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run server
python3 theirstack_mcp_server.py 
```

### 3. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run server
python3 main.py 
```

### 3. FrontEnd Setup

```bash
cd frontend
npm install
npm start

```


### 🔐 Environment Variables
Set the following environment variable for LLM integration:

THEIRSTACK_API_KEY=<api-key>
GOOGLE_API_KEY=<your_google_generative_ai_key>
