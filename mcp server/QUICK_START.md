# 🚀 Quick Start Guide - Rocket Control MCP Server

## ⚡ 5-Minute Setup

### 1. Install Dependencies
```bash
# On Ubuntu EC2 instance
sudo apt update
sudo apt install python3 python3-pip python3-venv

# Navigate to MCP server directory
cd "mcp server"

# Setup virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Start the MCP Server
```bash
# Replace with your actual backend EC2 IP
./start_server.sh http://your-backend-ec2-ip:8000
```

### 3. Test the Server
```bash
# In another terminal
source venv/bin/activate
python3 test_mcp_client.py --server-url http://localhost:8001
```

## 🔌 Cursor Integration

Add to your Cursor MCP configuration:

```json
{
  "mcpServers": {
    "rocket-control": {
      "command": "python3",
      "args": [
        "/full/path/to/mcp server/rocket_mcp_server.py",
        "--backend-url", 
        "http://your-backend-ec2-ip:8000"
      ]
    }
  }
}
```

## 🔌 n8n Integration

Use HTTP Request nodes with:
- **URL**: `http://your-mcp-server-ec2-ip:8001/jsonrpc`
- **Method**: POST
- **Headers**: `Content-Type: application/json`
- **Body**:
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

## 🧪 Quick Test Commands

```bash
# Test server health
curl http://localhost:8001/health

# Launch rocket
curl -X POST http://localhost:8001/jsonrpc \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"launch_rocket","arguments":{}}}'

# Get status
curl -X POST http://localhost:8001/jsonrpc \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_system_status","arguments":{}}}'
```

## 📋 Available MCP Tools

- `launch_rocket` - Launch the rocket
- `deploy_payload` - Deploy payload (after rocket launch)
- `run_diagnostics` - Run satellite diagnostics
- `get_system_status` - Get current status
- `reset_system` - Get reset instructions

## 🌐 Network Configuration

Make sure your EC2 security groups allow:
- **Port 8001** (MCP Server) - Inbound from your IP
- **Port 8000** (Backend) - Should already be configured

## 🐛 Troubleshooting

1. **Backend not accessible**: Check if your backend EC2 IP is correct
2. **Port conflicts**: Use `--port 8002` if 8001 is taken
3. **Permission denied**: Run `chmod +x start_server.sh`

## 📞 Need Help?

Check the full `README.md` for detailed instructions and troubleshooting.
