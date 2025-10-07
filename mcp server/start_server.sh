#!/bin/bash

echo "🚀 Rocket Control System MCP Server Startup Script"
echo "=================================================="

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed"
    echo "Please install Python3: sudo apt install python3 python3-pip"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "❌ Failed to create virtual environment"
        exit 1
    fi
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Check if backend URL is provided
if [ -n "$1" ]; then
    export ROCKET_BACKEND_URL="$1"
    echo "🌐 Using backend URL: $ROCKET_BACKEND_URL"
else
    echo "🌐 Using default backend URL: http://localhost:8000"
    echo "   To specify a different URL: ./start_server.sh http://your-backend-url:8000"
fi

# Start the server
echo
echo "🚀 Starting MCP Server..."
echo "📍 Server will be available on port 8001"
echo "🛑 Press Ctrl+C to stop the server"
echo
echo "=================================================="

python3 start_simple_server.py
