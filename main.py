import json
import os

import httpx
from fastmcp import FastMCP
from fastmcp.exceptions import ToolError
from fastmcp.server.openapi import MCPType, RouteMap

# Get required environment variables
BASE_URL = os.getenv("BASE_URL", "http://localhost:8080")
GITBUCKET_API_KEY = os.getenv("GITBUCKET_API_KEY", "test-api-key")

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

client = httpx.AsyncClient(
    base_url=BASE_URL,
    headers={"Authorization": f"token {GITBUCKET_API_KEY}"},
)

# Use absolute path for openapi.json
with open(os.path.join(SCRIPT_DIR, "openapi.json"), "r") as f:
    openapi_spec = json.load(f)

# Define route maps for specific endpoints
mcp = FastMCP.from_openapi(
    openapi_spec=openapi_spec,
    client=client,
    name="GitBucket MCP Server",
    route_maps=[
        RouteMap(
            methods=["GET"], pattern="^/api/v3/repositories$", mcp_type=MCPType.TOOL
        ),  # /api/v3/repositories
        RouteMap(
            methods=["GET"],
            pattern=r"^\/api\/v3\/repos\/[^\/]+\/[^\/]+$",
            mcp_type=MCPType.TOOL,
        ),  # /api/v3/repos/{owner}/{repository}
        RouteMap(
            methods=["GET", "POST"],
            pattern=r"^\/api\/v3\/repos\/[^\/]+\/[^\/]+\/issues$",
            mcp_type=MCPType.TOOL,
        ),  # /api/v3/repos/{owner}/{repository}/issues
        RouteMap(
            methods=["GET"],
            pattern=r"^\/api\/v3\/repos\/[^\/]+\/[^\/]+\/issues\/[^\/]+$",
            mcp_type=MCPType.TOOL,
        ),  # /api/v3/repos/{owner}/{repository}/issues/{issue_id}
        RouteMap(
            methods=["GET", "POST"],
            pattern=r"^\/api\/v3\/repos\/[^\/]+\/[^\/]+\/issues\/[^\/]+\/comments$",
            mcp_type=MCPType.TOOL,
        ),  # /api/v3/repos/{owner}/{repository}/issues/{issue_id}/comments
        RouteMap(
            methods=["GET", "POST"],
            pattern=r"^\/api\/v3\/repos\/[^\/]+\/[^\/]+\/pulls$",
            mcp_type=MCPType.TOOL,
        ),  # /api/v3/repos/{owner}/{repository}/pulls
        RouteMap(
            methods=["GET", "PATCH"],
            pattern=r"^\/api\/v3\/repos\/[^\/]+\/[^\/]+\/pulls\/[^\/]+$",
            mcp_type=MCPType.TOOL,
        ),  # /api/v3/repos/{owner}/{repository}/pulls/{pull_number}
        RouteMap(
            methods=["DELETE", "POST", "PUT", "PATCH"],
            pattern=r".*",
            mcp_type=MCPType.EXCLUDE,
        ),  # その他を除外
    ],
)

if __name__ == "__main__":
    mcp.run()

def main():
    """Entry point for the MCP server"""
    mcp.run()