import json
import os

import httpx
from dotenv import load_dotenv
from fastmcp import FastMCP

load_dotenv()
THEIRSTACK_API_KEY = os.getenv("THEIRSTACK_API_KEY", "THEIRSTACK_API_KEY not set in environment")
THEIRSTACK_API_BASE_URL = os.getenv("THEIRSTACK_API_BASE_URL")

client = httpx.AsyncClient(
    base_url=THEIRSTACK_API_BASE_URL,
    headers={"Authorization": f"Bearer {THEIRSTACK_API_KEY}"}
)

with open("TheirStack_API.json", "r") as f:
    openapi_spec = json.load(f)
# Define a simplified OpenAPI spec for JSONPlaceholder
# openapi_spec = {
#     "openapi": "3.0.0",
#     "info": {"title": "JSONPlaceholder API", "version": "1.0"},
#     "paths": {
#         "/users": {
#             "get": {
#                 "summary": "Get all users",
#                 "operationId": "get_users",
#                 "responses": {"200": {"description": "A list of users."}}
#             }
#         },
#         "/users/{id}": {
#             "get": {
#                 "summary": "Get a user by ID",
#                 "operationId": "get_user_by_id",
#                 "parameters": [{"name": "id", "in": "path", "required": True, "schema": {"type": "integer"}}],
#                 "responses": {"200": {"description": "A single user."}}
#             }
#         }
#     }
# }

# Create the MCP server from the OpenAPI spec
mcp = FastMCP.from_openapi(
    openapi_spec=openapi_spec,
    client=client,
    name="TheirStack_API MCP Server"
)

if __name__ == "__main__":
    mcp.run(transport="http", port=8000)