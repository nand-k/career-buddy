import os
import httpx
from dotenv import load_dotenv
from fastmcp import FastMCP
from typing import Any, Optional

load_dotenv()
THEIRSTACK_API_KEY = os.getenv("THEIRSTACK_API_KEY", "THEIRSTACK_API_KEY not set in environment")
THEIRSTACK_API_BASE = os.getenv("THEIRSTACK_API_BASE_URL")

# print(f"Using THEIRSTACK_API_KEY: {THEIRSTACK_API_KEY}")

mcp = FastMCP("TheirStackAPI")

def get_headers() -> dict:
    return {
        "Authorization": f"Bearer {THEIRSTACK_API_KEY}",
        "Content-Type": "application/json"
    }

@mcp.tool()
async def get_current_user_details() -> Any:
    """Retrieves the details of the logged-in user."""
    url = f"{THEIRSTACK_API_BASE}/v0/users/me"
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, headers=get_headers())
        return resp.json()

@mcp.tool()
async def list_all_company_lists() -> Any:
    """Get all the lists for the current user."""
    url = f"{THEIRSTACK_API_BASE}/v0/company_lists"
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, headers=get_headers())
        return resp.json()

@mcp.tool()
async def create_company_list(list_data: dict) -> Any:
    """Create a new company list. Pass list_data as a dict."""
    url = f"{THEIRSTACK_API_BASE}/v0/company_lists"
    async with httpx.AsyncClient() as client:
        resp = await client.post(url, headers=get_headers(), json=list_data)
        return resp.json()

@mcp.tool()
async def get_company_list(list_id: int) -> Any:
    """Get a company list by ID."""
    url = f"{THEIRSTACK_API_BASE}/v0/company_lists/{list_id}"
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, headers=get_headers())
        return resp.json()

@mcp.tool()
async def rename_company_list(list_id: int, rename_data: dict) -> Any:
    """Rename a company list. Pass rename_data as a dict."""
    url = f"{THEIRSTACK_API_BASE}/v0/company_lists/{list_id}"
    async with httpx.AsyncClient() as client:
        resp = await client.patch(url, headers=get_headers(), json=rename_data)
        return resp.json()

@mcp.tool()
async def delete_company_list(list_id: int) -> Any:
    """Delete a company list by ID."""
    url = f"{THEIRSTACK_API_BASE}/v0/company_lists/{list_id}"
    async with httpx.AsyncClient() as client:
        resp = await client.delete(url, headers=get_headers())
        return resp.json()

@mcp.tool()
async def get_companies_from_list(list_id: int, order_by: Optional[str] = None, order_direction: Optional[str] = None, company_name_partial: Optional[str] = None, limit: Optional[int] = None, page: Optional[int] = None, offset: Optional[int] = None) -> Any:
    """Get companies from a list. Optional filters: order_by, order_direction, company_name_partial, limit, page, offset."""
    url = f"{THEIRSTACK_API_BASE}/v0/company_lists/{list_id}/companies"
    params = {}
    if order_by: params["order_by"] = order_by
    if order_direction: params["order_direction"] = order_direction
    if company_name_partial: params["company_name_partial"] = company_name_partial
    if limit: params["limit"] = limit
    if page: params["page"] = page
    if offset: params["offset"] = offset
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, headers=get_headers(), params=params)
        return resp.json()

@mcp.tool()
async def add_companies_to_list(list_id: int, companies_data: dict) -> Any:
    """Add companies to a list. Pass companies_data as a dict."""
    url = f"{THEIRSTACK_API_BASE}/v0/company_lists/{list_id}/add_companies"
    async with httpx.AsyncClient() as client:
        resp = await client.post(url, headers=get_headers(), json=companies_data)
        return resp.json()

@mcp.tool()
async def duplicate_company_list(list_id: int) -> Any:
    """Duplicate a company list by ID."""
    url = f"{THEIRSTACK_API_BASE}/v0/company_lists/{list_id}/duplicate"
    async with httpx.AsyncClient() as client:
        resp = await client.post(url, headers=get_headers())
        return resp.json()

@mcp.tool()
async def remove_companies_from_list(list_id: int, companies_data: dict) -> Any:
    """Remove companies from a list. Pass companies_data as a dict."""
    url = f"{THEIRSTACK_API_BASE}/v0/company_lists/{list_id}/remove_companies"
    async with httpx.AsyncClient() as client:
        resp = await client.post(url, headers=get_headers(), json=companies_data)
        return resp.json()

if __name__ == "__main__":
    print("Starting TheirStack MCP server with tools...")
    mcp.run(transport="http",
        host="127.0.0.1",
        port=4200,
        path="/mcp",
        log_level="info")