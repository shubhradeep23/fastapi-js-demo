#!/usr/bin/env python3
"""
Rocket Control System - Development Server Starter
This script helps start the FastAPI server with proper configuration.
"""

import subprocess
import sys
import os
import webbrowser
import time
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed."""
    try:
        import fastapi
        import uvicorn
        print("✅ All dependencies are installed.")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def start_server():
    """Start the FastAPI server."""
    print("🚀 Starting Rocket Control System...")
    print("📍 Server will be available at: http://localhost:8000")
    print("📖 API Documentation: http://localhost:8000/docs")
    print("🛑 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Start the server
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "main:app", 
            "--host", "0.0.0.0", 
            "--port", "8000", 
            "--reload"
        ])
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user.")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

def open_browser():
    """Open the frontend in the default browser."""
    html_file = Path(__file__).parent / "index.html"
    if html_file.exists():
        webbrowser.open(f"file://{html_file.absolute()}")
        print("🌐 Frontend opened in browser.")
    else:
        print("❌ index.html not found. Please make sure you're in the correct directory.")

def main():
    """Main function."""
    print("=" * 60)
    print("🚀 ROCKET CONTROL SYSTEM - DEVELOPMENT SERVER")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not Path("main.py").exists():
        print("❌ main.py not found. Please run this script from the project directory.")
        sys.exit(1)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Ask user if they want to open browser
    try:
        response = input("\n🌐 Open frontend in browser automatically? (y/n): ").lower().strip()
        if response in ['y', 'yes']:
            # Open browser after a short delay
            import threading
            def delayed_open():
                time.sleep(2)
                open_browser()
            threading.Thread(target=delayed_open, daemon=True).start()
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
        sys.exit(0)
    
    # Start the server
    start_server()

if __name__ == "__main__":
    main()
