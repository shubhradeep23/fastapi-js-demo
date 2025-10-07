#!/usr/bin/env python3
"""
Health check script for Rocket Control System MCP Server
"""

import asyncio
import httpx
import sys
import json
from typing import Dict, Any

async def check_backend_health(backend_url: str) -> Dict[str, Any]:
    """Check if the FastAPI backend is accessible"""
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(f"{backend_url}/status")
            response.raise_for_status()
            data = response.json()
            return {
                "status": "healthy",
                "backend_url": backend_url,
                "response": data
            }
    except Exception as e:
        return {
            "status": "unhealthy",
            "backend_url": backend_url,
            "error": str(e)
        }

async def check_mcp_server_health(mcp_url: str) -> Dict[str, Any]:
    """Check if the MCP server is accessible"""
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            # Try to list tools
            payload = {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/list"
            }
            response = await client.post(
                f"{mcp_url}/jsonrpc",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()
            data = response.json()
            return {
                "status": "healthy",
                "mcp_url": mcp_url,
                "response": data
            }
    except Exception as e:
        return {
            "status": "unhealthy",
            "mcp_url": mcp_url,
            "error": str(e)
        }

async def main():
    """Main health check function"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Health check for Rocket Control System")
    parser.add_argument("--backend-url", default="http://localhost:8000",
                       help="FastAPI backend URL")
    parser.add_argument("--mcp-url", default="http://localhost:8001",
                       help="MCP server URL")
    parser.add_argument("--json", action="store_true",
                       help="Output results in JSON format")
    
    args = parser.parse_args()
    
    print("🏥 Rocket Control System Health Check")
    print("=" * 40)
    
    # Check backend
    print(f"\n🔍 Checking backend: {args.backend_url}")
    backend_health = await check_backend_health(args.backend_url)
    
    # Check MCP server
    print(f"\n🔍 Checking MCP server: {args.mcp_url}")
    mcp_health = await check_mcp_server_health(args.mcp_url)
    
    # Output results
    if args.json:
        result = {
            "backend": backend_health,
            "mcp_server": mcp_health,
            "overall_status": "healthy" if (
                backend_health["status"] == "healthy" and 
                mcp_health["status"] == "healthy"
            ) else "unhealthy"
        }
        print(json.dumps(result, indent=2))
    else:
        # Backend status
        if backend_health["status"] == "healthy":
            print("✅ Backend is healthy")
            if "response" in backend_health:
                status = backend_health["response"]
                print(f"   Rocket launched: {status.get('rocket_launched', 'unknown')}")
                print(f"   Payload deployed: {status.get('payload_deployed', 'unknown')}")
                print(f"   Diagnostics running: {status.get('diagnostics_running', 'unknown')}")
        else:
            print("❌ Backend is unhealthy")
            print(f"   Error: {backend_health.get('error', 'Unknown error')}")
        
        # MCP server status
        if mcp_health["status"] == "healthy":
            print("✅ MCP server is healthy")
            if "response" in mcp_health:
                tools = mcp_health["response"].get("result", {}).get("tools", [])
                print(f"   Available tools: {len(tools)}")
                for tool in tools:
                    print(f"     - {tool.get('name', 'unknown')}")
        else:
            print("❌ MCP server is unhealthy")
            print(f"   Error: {mcp_health.get('error', 'Unknown error')}")
        
        # Overall status
        overall_healthy = (
            backend_health["status"] == "healthy" and 
            mcp_health["status"] == "healthy"
        )
        print(f"\n🎯 Overall Status: {'✅ Healthy' if overall_healthy else '❌ Unhealthy'}")
    
    # Exit with appropriate code
    sys.exit(0 if (
        backend_health["status"] == "healthy" and 
        mcp_health["status"] == "healthy"
    ) else 1)

if __name__ == "__main__":
    asyncio.run(main())
