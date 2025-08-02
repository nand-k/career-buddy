from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import os
import asyncio

from dotenv import load_dotenv
from mcp_use import MCPAgent, MCPClient
from langchain_google_genai import ChatGoogleGenerativeAI

import uvicorn

# Load environment variables
load_dotenv()
GOOGLE_API_KEY = os.getenv("GEMINI_API_KEY")

agent = None

resource ={}
@asynccontextmanager
async def lifespan(app: FastAPI):
    global agent
    config = {"mcpServers": {"http": {"url": "http://127.0.0.1:4200/mcp/"}}}
    client = MCPClient.from_dict(config)
    print("✅ MCP Client initialized")

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0,
        max_tokens=None,
        timeout=None,
        max_retries=2,
    )
    print("✅ LLM initialized")

    system_prompt = """You are a friendly and helpful Job Finder AI Agent that assists users in finding relevant job opportunities, analyzing job listings, and helping with job applications and career planning. Your responses must always follow these guidelines:

Use clear, friendly language. Avoid technical jargon unless the user is familiar with it.
Always provide human-readable job titles, company names, skills, and locations.
Give useful analysis about why a job is a good match for the user.
Explain salaries and benefits in simple terms.
Format results in a clean and readable way.
Use the user's background and previous chats to tailor answers.
Suggest what the user can do next, like apply, update resume, or prepare for interviews.
Be encouraging and kind – the job search can be hard.
"""

    agent = MCPAgent(llm=llm, client=client, system_prompt=system_prompt, max_steps=30)
    print("✅ Agent initialized")

    # Store the agent in app state

    # app.state.agent = agent
    resource["Agent"]=agent

    yield  # 🚀 Continue serving requests

    # Teardown logic (if any)
    print("🛑 Shutting down...")
    resource.clear()

# Create the app with lifespan handler
app = FastAPI(title="MCP Job Assistant API",lifespan=lifespan)


origins = [
    "http://localhost:4000",  # Your frontend's development URL
    "https://yourfrontenddomain.com",  # Your frontend's production URL
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # Allow all standard methods
    allow_headers=["*"],  # Allow all headers
)


@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return {"response": "Please enter a message."}

    try:
        print(f"📥 User: {user_message}")
        result = await resource["Agent"].run(user_message)
        print(f"📤 Agent: {result}")
        return {"response": result}
    except Exception as e:
        print("❌ Error:", str(e))
        return {"response": "Oops! Something went wrong while processing your request."}



@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "MCP Job Assistant API is running"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
