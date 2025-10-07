#!/usr/bin/env python3
"""
Simple Rocket Control System MCP Server
Alternative implementation to avoid asyncio conflicts
"""

import logging
import json
import httpx
from typing import Any, Dict
from fastmcp import FastMCP

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SimpleRocketMCPServer:
    """Simple MCP Server for Rocket Control System"""
    
    def __init__(self, backend_url: str = "http://localhost:8000"):
        self.backend_url = backend_url.rstrip('/')
        self.mcp = FastMCP("Rocket Control System")
        self.client = httpx.Client(timeout=30.0)
        self._setup_tools()
        self._setup_resources()
    
    def _setup_tools(self):
        """Setup MCP tools for rocket operations"""
        
        @self.mcp.tool()
        def launch_rocket() -> Dict[str, Any]:
            """Launch the rocket. Returns success status and updated system state."""
            try:
                response = self.client.post(f"{self.backend_url}/launch-rocket")
                response.raise_for_status()
                data = response.json()
                
                return {
                    "success": True,
                    "message": data.get("message", "Rocket launched successfully"),
                    "rocket_launched": data.get("rocket_launched", True),
                    "payload_deployed": data.get("payload_deployed", False),
                    "diagnostics_running": data.get("diagnostics_running", False)
                }
            except httpx.HTTPError as e:
                logger.error(f"Failed to launch rocket: {e}")
                return {
                    "success": False,
                    "error": f"HTTP error: {str(e)}",
                    "message": "Failed to launch rocket"
                }
            except Exception as e:
                logger.error(f"Unexpected error launching rocket: {e}")
                return {
                    "success": False,
                    "error": str(e),
                    "message": "Unexpected error occurred"
                }
        
        @self.mcp.tool()
        def deploy_payload() -> Dict[str, Any]:
            """Deploy payload in space. Requires rocket to be launched first."""
            try:
                response = self.client.post(f"{self.backend_url}/deploy-payload")
                response.raise_for_status()
                data = response.json()
                
                return {
                    "success": True,
                    "message": data.get("message", "Payload deployed successfully"),
                    "rocket_launched": data.get("rocket_launched", True),
                    "payload_deployed": data.get("payload_deployed", True),
                    "diagnostics_running": data.get("diagnostics_running", False)
                }
            except httpx.HTTPError as e:
                if e.response and e.response.status_code == 400:
                    return {
                        "success": False,
                        "error": "Rocket not launched",
                        "message": "Cannot deploy payload: Rocket must be launched first!"
                    }
                logger.error(f"Failed to deploy payload: {e}")
                return {
                    "success": False,
                    "error": f"HTTP error: {str(e)}",
                    "message": "Failed to deploy payload"
                }
            except Exception as e:
                logger.error(f"Unexpected error deploying payload: {e}")
                return {
                    "success": False,
                    "error": str(e),
                    "message": "Unexpected error occurred"
                }
        
        @self.mcp.tool()
        def run_diagnostics() -> Dict[str, Any]:
            """Run satellite diagnostics. Returns diagnostic status."""
            try:
                response = self.client.post(f"{self.backend_url}/satellite-diagnostics")
                response.raise_for_status()
                data = response.json()
                
                return {
                    "success": True,
                    "message": data.get("message", "Diagnostics running successfully"),
                    "rocket_launched": data.get("rocket_launched", False),
                    "payload_deployed": data.get("payload_deployed", False),
                    "diagnostics_running": data.get("diagnostics_running", True)
                }
            except httpx.HTTPError as e:
                logger.error(f"Failed to run diagnostics: {e}")
                return {
                    "success": False,
                    "error": f"HTTP error: {str(e)}",
                    "message": "Failed to run diagnostics"
                }
            except Exception as e:
                logger.error(f"Unexpected error running diagnostics: {e}")
                return {
                    "success": False,
                    "error": str(e),
                    "message": "Unexpected error occurred"
                }
        
        @self.mcp.tool()
        def get_system_status() -> Dict[str, Any]:
            """Get current status of all rocket control systems."""
            try:
                response = self.client.get(f"{self.backend_url}/status")
                response.raise_for_status()
                data = response.json()
                
                return {
                    "success": True,
                    "message": "System status retrieved successfully",
                    "rocket_launched": data.get("rocket_launched", False),
                    "payload_deployed": data.get("payload_deployed", False),
                    "diagnostics_running": data.get("diagnostics_running", False),
                    "status": data.get("status", "unknown")
                }
            except httpx.HTTPError as e:
                logger.error(f"Failed to get system status: {e}")
                return {
                    "success": False,
                    "error": f"HTTP error: {str(e)}",
                    "message": "Failed to retrieve system status"
                }
            except Exception as e:
                logger.error(f"Unexpected error getting status: {e}")
                return {
                    "success": False,
                    "error": str(e),
                    "message": "Unexpected error occurred"
                }
    
    def _setup_resources(self):
        """Setup MCP resources for system information"""
        
        @self.mcp.resource("rocket://system/info")
        def get_system_info() -> str:
            """Get information about the rocket control system."""
            try:
                response = self.client.get(f"{self.backend_url}/status")
                response.raise_for_status()
                data = response.json()
                
                info = {
                    "system_name": "Rocket Control System",
                    "backend_url": self.backend_url,
                    "current_status": {
                        "rocket_launched": data.get("rocket_launched", False),
                        "payload_deployed": data.get("payload_deployed", False),
                        "diagnostics_running": data.get("diagnostics_running", False)
                    },
                    "available_operations": [
                        "launch_rocket",
                        "deploy_payload", 
                        "run_diagnostics",
                        "get_system_status"
                    ]
                }
                return json.dumps(info, indent=2)
            except Exception as e:
                logger.error(f"Failed to get system info: {e}")
                return json.dumps({
                    "error": f"Failed to connect to backend: {str(e)}",
                    "backend_url": self.backend_url
                }, indent=2)
        
        @self.mcp.resource("rocket://system/endpoints")
        def get_available_endpoints() -> str:
            """Get list of available API endpoints."""
            endpoints = {
                "backend_base_url": self.backend_url,
                "available_endpoints": {
                    "GET /status": "Get current system status",
                    "POST /launch-rocket": "Launch the rocket",
                    "POST /deploy-payload": "Deploy payload (requires rocket launch)",
                    "POST /satellite-diagnostics": "Run satellite diagnostics",
                    "GET /docs": "API documentation (Swagger UI)",
                    "GET /redoc": "API documentation (ReDoc)"
                },
                "mcp_tools": [
                    "launch_rocket",
                    "deploy_payload",
                    "run_diagnostics", 
                    "get_system_status"
                ]
            }
            return json.dumps(endpoints, indent=2)
    
    def health_check(self) -> Dict[str, Any]:
        """Check if the backend is accessible."""
        try:
            response = self.client.get(f"{self.backend_url}/status", timeout=5.0)
            response.raise_for_status()
            return {
                "status": "healthy",
                "backend_url": self.backend_url,
                "backend_status": "accessible"
            }
        except Exception as e:
            return {
                "status": "unhealthy", 
                "backend_url": self.backend_url,
                "error": str(e)
            }
    
    def run_server(self, host: str = "0.0.0.0", port: int = 8001):
        """Run the MCP server with HTTP transport."""
        logger.info(f"Starting Rocket Control MCP Server on {host}:{port}")
        logger.info(f"Backend URL: {self.backend_url}")
        
        # Perform health check
        health = self.health_check()
        if health["status"] == "healthy":
            logger.info("✅ Backend is accessible")
        else:
            logger.warning(f"⚠️ Backend may not be accessible: {health.get('error', 'Unknown error')}")
        
        # Start the server
        self.mcp.run(transport="http", host=host, port=port)

def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Simple Rocket Control System MCP Server")
    parser.add_argument("--backend-url", default="http://localhost:8000", 
                       help="FastAPI backend URL (default: http://localhost:8000)")
    parser.add_argument("--host", default="0.0.0.0", 
                       help="MCP server host (default: 0.0.0.0)")
    parser.add_argument("--port", type=int, default=8001, 
                       help="MCP server port (default: 8001)")
    
    args = parser.parse_args()
    
    server = SimpleRocketMCPServer(backend_url=args.backend_url)
    server.run_server(host=args.host, port=args.port)

if __name__ == "__main__":
    main()
