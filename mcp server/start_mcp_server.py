#!/usr/bin/env python3
"""
Startup script for Rocket Control System MCP Server
"""

import asyncio
import logging
import sys
from pathlib import Path

# Add current directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from rocket_mcp_server import RocketMCPServer
from config import load_config

def setup_logging(config):
    """Setup logging configuration."""
    logging.basicConfig(
        level=getattr(logging, config["log_level"]),
        format=config["log_format"],
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler("rocket_mcp_server.log")
        ]
    )

async def main():
    """Main startup function."""
    print("🚀 Rocket Control System MCP Server")
    print("=" * 50)
    
    # Load configuration
    config = load_config()
    
    # Setup logging
    setup_logging(config)
    logger = logging.getLogger(__name__)
    
    # Display configuration
    print(f"Backend URL: {config['backend_url']}")
    print(f"Server Host: {config['server_host']}")
    print(f"Server Port: {config['server_port']}")
    print(f"Log Level: {config['log_level']}")
    print("-" * 50)
    
    try:
        # Create and run server
        server = RocketMCPServer(backend_url=config["backend_url"])
        await server.run_server(
            host=config["server_host"],
            port=config["server_port"]
        )
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user.")
        logger.info("Server stopped by user")
    except Exception as e:
        print(f"❌ Server error: {e}")
        logger.error(f"Server error: {e}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
