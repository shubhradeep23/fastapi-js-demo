#!/usr/bin/env python3
"""
Quick test script to verify the MCP server fix
"""

import sys
import os
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

def test_import():
    """Test if we can import the modules without errors"""
    try:
        from rocket_mcp_server_simple import SimpleRocketMCPServer
        print("✅ Successfully imported SimpleRocketMCPServer")
        return True
    except Exception as e:
        print(f"❌ Failed to import SimpleRocketMCPServer: {e}")
        return False

def test_server_creation():
    """Test if we can create a server instance"""
    try:
        from rocket_mcp_server_simple import SimpleRocketMCPServer
        server = SimpleRocketMCPServer("http://localhost:8000")
        print("✅ Successfully created server instance")
        return True
    except Exception as e:
        print(f"❌ Failed to create server instance: {e}")
        return False

def test_health_check():
    """Test health check functionality"""
    try:
        from rocket_mcp_server_simple import SimpleRocketMCPServer
        server = SimpleRocketMCPServer("http://localhost:8000")
        health = server.health_check()
        print(f"✅ Health check completed: {health['status']}")
        return True
    except Exception as e:
        print(f"❌ Health check failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing MCP Server Fix")
    print("=" * 30)
    
    tests = [
        ("Import Test", test_import),
        ("Server Creation Test", test_server_creation),
        ("Health Check Test", test_health_check)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n🔍 Running {test_name}...")
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} crashed: {e}")
            results.append((test_name, False))
    
    print("\n📊 Test Results:")
    print("-" * 30)
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
    
    all_passed = all(result for _, result in results)
    if all_passed:
        print("\n🎉 All tests passed! The server should work now.")
        print("Try running: ./start_server.sh")
    else:
        print("\n⚠️ Some tests failed. Check the errors above.")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
