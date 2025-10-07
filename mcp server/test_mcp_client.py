#!/usr/bin/env python3
"""
Test client for Rocket Control System MCP Server
"""

import asyncio
import json
import httpx
from typing import Dict, Any

class MCPTestClient:
    """Simple MCP client for testing the rocket control server"""
    
    def __init__(self, server_url: str = "http://localhost:8001"):
        self.server_url = server_url.rstrip('/')
        self.client = httpx.AsyncClient(timeout=30.0)
    
    async def call_tool(self, tool_name: str, arguments: Dict[str, Any] = None) -> Dict[str, Any]:
        """Call an MCP tool"""
        try:
            payload = {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/call",
                "params": {
                    "name": tool_name,
                    "arguments": arguments or {}
                }
            }
            
            response = await self.client.post(
                f"{self.server_url}/jsonrpc",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()
            
            return response.json()
        except Exception as e:
            return {"error": str(e)}
    
    async def get_resources(self) -> Dict[str, Any]:
        """Get available resources"""
        try:
            payload = {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "resources/list"
            }
            
            response = await self.client.post(
                f"{self.server_url}/jsonrpc",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()
            
            return response.json()
        except Exception as e:
            return {"error": str(e)}
    
    async def get_tools(self) -> Dict[str, Any]:
        """Get available tools"""
        try:
            payload = {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/list"
            }
            
            response = await self.client.post(
                f"{self.server_url}/jsonrpc",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()
            
            return response.json()
        except Exception as e:
            return {"error": str(e)}
    
    async def test_all_operations(self):
        """Test all rocket control operations"""
        print("🚀 Testing Rocket Control System MCP Server")
        print("=" * 50)
        
        # Test 1: Get system status
        print("\n1️⃣ Testing get_system_status...")
        result = await self.call_tool("get_system_status")
        print(f"Result: {json.dumps(result, indent=2)}")
        
        # Test 2: Launch rocket
        print("\n2️⃣ Testing launch_rocket...")
        result = await self.call_tool("launch_rocket")
        print(f"Result: {json.dumps(result, indent=2)}")
        
        # Test 3: Deploy payload
        print("\n3️⃣ Testing deploy_payload...")
        result = await self.call_tool("deploy_payload")
        print(f"Result: {json.dumps(result, indent=2)}")
        
        # Test 4: Run diagnostics
        print("\n4️⃣ Testing run_diagnostics...")
        result = await self.call_tool("run_diagnostics")
        print(f"Result: {json.dumps(result, indent=2)}")
        
        # Test 5: Get final status
        print("\n5️⃣ Testing final status...")
        result = await self.call_tool("get_system_status")
        print(f"Result: {json.dumps(result, indent=2)}")
        
        print("\n✅ All tests completed!")
    
    async def list_available_tools(self):
        """List all available tools and resources"""
        print("📋 Available MCP Tools and Resources")
        print("=" * 40)
        
        tools_result = await self.get_tools()
        print(f"\nTools: {json.dumps(tools_result, indent=2)}")
        
        resources_result = await self.get_resources()
        print(f"\nResources: {json.dumps(resources_result, indent=2)}")

async def main():
    """Main test function"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Test Rocket Control System MCP Server")
    parser.add_argument("--server-url", default="http://localhost:8001",
                       help="MCP server URL (default: http://localhost:8001)")
    parser.add_argument("--list-only", action="store_true",
                       help="Only list available tools and resources")
    
    args = parser.parse_args()
    
    client = MCPTestClient(server_url=args.server_url)
    
    try:
        if args.list_only:
            await client.list_available_tools()
        else:
            await client.test_all_operations()
    except KeyboardInterrupt:
        print("\n🛑 Test interrupted by user")
    except Exception as e:
        print(f"❌ Test error: {e}")

if __name__ == "__main__":
    asyncio.run(main())
