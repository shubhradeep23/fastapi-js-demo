# 🚀 Rocket Control System MCP Server

A Model Context Protocol (MCP) server that provides AI clients with access to the Rocket Control System backend APIs.

## 📋 Overview

This MCP server acts as a wrapper around the existing FastAPI Rocket Control System, allowing AI clients like Cursor and n8n to interact with rocket operations through a standardized MCP interface.

## 🛠️ Features

### MCP Tools (Actions)
- `launch_rocket` - Launch the rocket
- `deploy_payload` - Deploy payload in space (requires rocket launch)
- `run_diagnostics` - Run satellite diagnostics
- `get_system_status` - Get current system status
- `reset_system` - Get reset instructions

### MCP Resources (Data)
- `rocket://system/info` - System information and current status
- `rocket://system/endpoints` - Available API endpoints and MCP tools

## 📦 Installation on Ubuntu Linux

### Prerequisites
```bash
# Update system packages
sudo apt update

# Install Python 3 and pip
sudo apt install python3 python3-pip python3-venv

# Verify installation
python3 --version
pip3 --version
```

### Setup MCP Server

1. **Navigate to MCP server directory**
   ```bash
   cd "mcp server"
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   ```

3. **Activate virtual environment**
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Make startup script executable**
   ```bash
   chmod +x start_server.sh
   ```

## 🚀 Running the MCP Server

### Method 1: Using Startup Script (Recommended)
```bash
# Start with default backend URL (http://localhost:8000)
./start_server.sh

# Start with custom backend URL
./start_server.sh http://your-backend-ec2-ip:8000
```

### Method 2: Using Python Script
```bash
# Activate virtual environment
source venv/bin/activate

# Start server with default settings
python3 start_mcp_server.py

# Start with custom backend URL
ROCKET_BACKEND_URL=http://your-backend-ec2-ip:8000 python3 start_mcp_server.py
```

### Method 3: Direct Python Execution
```bash
# Activate virtual environment
source venv/bin/activate

# Start with command line arguments
python3 rocket_mcp_server.py --backend-url http://your-backend-ec2-ip:8000 --port 8001
```

## 🔧 Configuration

### Environment Variables
- `ROCKET_BACKEND_URL` - FastAPI backend URL (default: http://localhost:8000)
- `ROCKET_MCP_HOST` - MCP server host (default: 0.0.0.0)
- `ROCKET_MCP_PORT` - MCP server port (default: 8001)
- `ROCKET_LOG_LEVEL` - Log level (default: INFO)

### Example Configuration
```bash
export ROCKET_BACKEND_URL="http://your-backend-ec2-ip:8000"
export ROCKET_MCP_PORT="8001"
export ROCKET_LOG_LEVEL="DEBUG"
```

## 🧪 Testing the MCP Server

### 1. Test with Built-in Client
```bash
# Activate virtual environment
source venv/bin/activate

# Run comprehensive tests
python3 test_mcp_client.py --server-url http://localhost:8001

# List available tools only
python3 test_mcp_client.py --server-url http://localhost:8001 --list-only
```

### 2. Test with curl
```bash
# Test server health
curl -X POST http://localhost:8001/jsonrpc \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'

# Test launch rocket
curl -X POST http://localhost:8001/jsonrpc \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"launch_rocket","arguments":{}}}'
```

### 3. Test Backend Connectivity
```bash
# Test if backend is accessible
curl http://your-backend-ec2-ip:8000/status
```

## 🔌 Integration with Cursor

Add the following configuration to your Cursor MCP settings:

### Cursor MCP Configuration (JSON)
```json
{
  "mcpServers": {
    "rocket-control": {
      "command": "python3",
      "args": ["/path/to/mcp server/rocket_mcp_server.py", "--backend-url", "http://your-backend-ec2-ip:8000"],
      "env": {
        "PYTHONPATH": "/path/to/mcp server"
      }
    }
  }
}
```

### Alternative Configuration (Direct HTTP)
```json
{
  "mcpServers": {
    "rocket-control-http": {
      "url": "http://your-mcp-server-ec2-ip:8001",
      "transport": "http"
    }
  }
}
```

## 🔌 Integration with n8n

### 1. HTTP Request Node Configuration
- **Method**: POST
- **URL**: `http://your-mcp-server-ec2-ip:8001/jsonrpc`
- **Headers**: `Content-Type: application/json`
- **Body** (JSON):
  ```json
  {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/call",
    "params": {
      "name": "launch_rocket",
      "arguments": {}
    }
  }
  ```

### 2. n8n Workflow Examples

#### Launch Rocket Workflow
```json
{
  "nodes": [
    {
      "name": "Launch Rocket",
      "type": "n8n-nodes-base.httpRequest",
      "parameters": {
        "method": "POST",
        "url": "http://your-mcp-server-ec2-ip:8001/jsonrpc",
        "headers": {
          "Content-Type": "application/json"
        },
        "body": {
          "jsonrpc": "2.0",
          "id": 1,
          "method": "tools/call",
          "params": {
            "name": "launch_rocket",
            "arguments": {}
          }
        }
      }
    }
  ]
}
```

## 📊 Monitoring and Logs

### Log Files
- **Server logs**: `rocket_mcp_server.log`
- **Console output**: Real-time server status

### Health Checks
```bash
# Check if MCP server is running
curl http://localhost:8001/health

# Check backend connectivity
curl http://your-backend-ec2-ip:8000/status
```

## 🐛 Troubleshooting

### Common Issues

1. **"Backend not accessible" error**
   ```bash
   # Check if backend is running
   curl http://your-backend-ec2-ip:8000/status
   
   # Check network connectivity
   ping your-backend-ec2-ip
   ```

2. **"Port already in use" error**
   ```bash
   # Find process using port 8001
   sudo lsof -i :8001
   
   # Kill process or use different port
   python3 rocket_mcp_server.py --port 8002
   ```

3. **"Module not found" errors**
   ```bash
   # Make sure virtual environment is activated
   source venv/bin/activate
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

4. **Permission denied on startup script**
   ```bash
   # Make script executable
   chmod +x start_server.sh
   ```

### Debug Mode
```bash
# Enable debug logging
export ROCKET_LOG_LEVEL=DEBUG
python3 start_mcp_server.py
```

## 🔒 Security Considerations

- **No authentication** is implemented (as requested)
- **CORS enabled** for cross-origin requests
- **Bind to all interfaces** (0.0.0.0) for EC2 deployment
- **Consider adding authentication** for production use

## 📈 Performance

- **HTTP transport** for streamable connections
- **Async operations** for better performance
- **Connection pooling** with httpx client
- **Health checks** for monitoring

## 🔄 API Mapping

| MCP Tool | FastAPI Endpoint | Description |
|----------|------------------|-------------|
| `launch_rocket` | `POST /launch-rocket` | Launch rocket |
| `deploy_payload` | `POST /deploy-payload` | Deploy payload |
| `run_diagnostics` | `POST /satellite-diagnostics` | Run diagnostics |
| `get_system_status` | `GET /status` | Get system status |

## 📞 Support

For issues or questions:
1. Check the logs in `rocket_mcp_server.log`
2. Verify backend connectivity
3. Test with the built-in test client
4. Check network and firewall settings

---

**Happy Rocket Controlling! 🚀**
