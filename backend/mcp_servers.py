"""
MCP server configurations and setup for security analysis tools.
"""

from typing import Dict, Any
from agents.mcp import MCPServerStdio, create_static_tool_filter


def get_semgrep_server_params() -> Dict[str, Any]:
    """Get configuration parameters for the Semgrep MCP server."""
    # No Semgrep token is needed, because the scan runs locally
    env = {"PYTHONUNBUFFERED": "1"}  # Ensure output is not buffered

    return {"command": "semgrep", "args": ["mcp"], "env": env}


def create_semgrep_server() -> MCPServerStdio:
    """Create and configure the Semgrep MCP server instance."""
    params = get_semgrep_server_params()
    return MCPServerStdio(
        params=params,
        client_session_timeout_seconds=240,
        tool_filter=create_static_tool_filter(allowed_tool_names=["semgrep_scan"]),
    )
