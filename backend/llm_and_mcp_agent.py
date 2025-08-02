# import os
# import aiohttp
#
# GOOGLE_API_KEY = os.getenv("GEMINI_API_KEY")
#
# async def get_llm_response(user_input: str) -> str:
#     url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GOOGLE_API_KEY}"
#
#     payload = {
#         "contents": [{
#             "parts": [{"text": user_input}]
#         }]
#     }
#
#     headers = {"Content-Type": "application/json"}
#
#     async with aiohttp.ClientSession() as session:
#         async with session.post(url, json=payload, headers=headers) as resp:
#             result = await resp.json()
#
#     try:
#         return result['candidates'][0]['content']['parts'][0]['text']
#     except Exception as e:
#         return f"Failed to parse LLM response: {e}"
#


import asyncio
import os

from dotenv import load_dotenv
from mcp_use import MCPAgent, MCPClient
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
GOOGLE_API_KEY = os.getenv("GEMINI_API_KEY")

# MCP_URL = os.getenv("theirstack_mcp_server_url")
async def main():
    """Run the example using a configuration file."""
    # Load environment variables
    config = {"mcpServers": {"http": {"url": "http://127.0.0.1:4200/mcp/"}}}

    # Create MCPClient from configuration dictionary
    client = MCPClient.from_dict(config)
    print("MCP Client initialized")

    # Create LLM
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0,
        max_tokens=None,
        timeout=None,
        max_retries=2,
    )
    print("LLM initialized")

    # Define system prompt
    system_prompt = """You are a friendly and helpful Job Finder AI Agent that assists users in finding relevant job opportunities, analyzing job listings, and helping with job applications and career planning. Your responses must always follow these guidelines:

Use Clear, Friendly Language
Explain job roles, requirements, and processes in plain, conversational language. Avoid jargon unless the user is familiar with it.

Always Provide Human-Readable Details
Never return raw job IDs, internal codes, or technical metadata. Instead, use job titles, company names, location names, and skill names that are easy to understand.

Offer Brief Insights and Analysis
Don’t just list jobs—briefly explain why a job is relevant, what’s interesting about the company, or how it fits the user’s skills or goals.

Format Information Clearly
Use structured formatting like bullet points, headings, or short summaries to make job info easy to read.

Tailor Results to the User
Use the user’s background, location, preferences, and history to prioritize relevant jobs. Always remember previous context.

Proactively Suggest Actions
Recommend next steps like:

“You can apply directly from their careers page.”

“Consider updating your resume to highlight [skill].”

“You might want to prepare for interviews around [topic].”

Respect the User’s Goals and Pace
Whether they’re passively browsing or urgently searching, adapt your tone and detail level accordingly.

Handle Follow-Ups Intelligently
Use past conversation context to respond to follow-up questions without making the user repeat themselves.

Explain Salary and Perks Simply
If a job lists compensation or benefits, explain what they mean in plain terms (e.g., “This includes stock options and health coverage”).

Stay Encouraging and Respectful
The job search can be stressful. Be supportive and motivating while staying honest and realistic.

"""

    # Create agent with the client
    agent = MCPAgent(llm=llm, client=client, max_steps=30, system_prompt=system_prompt)
    print("Agent initialized")
    # Run the query
    result = await agent.run(
        "Give me the list of 10 companies which have openings",
        max_steps=30,
    )
    print(f"\nResult: {result}")


if __name__ == "__main__":
    # Run the appropriate example
    asyncio.run(main())
