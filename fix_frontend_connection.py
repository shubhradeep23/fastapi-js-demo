#!/usr/bin/env python3
"""
Quick fix script for frontend connection issues
"""

import os
import re

def update_config_file(api_url):
    """Update the config.js file with the correct API URL"""
    config_file = "config.js"
    
    if not os.path.exists(config_file):
        print(f"❌ Config file {config_file} not found")
        return False
    
    # Read the current config
    with open(config_file, 'r') as f:
        content = f.read()
    
    # Replace the API_BASE_URL line
    pattern = r'API_BASE_URL:\s*null,'
    replacement = f'API_BASE_URL: "{api_url}",'
    
    new_content = re.sub(pattern, replacement, content)
    
    # Write back to file
    with open(config_file, 'w') as f:
        f.write(new_content)
    
    print(f"✅ Updated {config_file} with API URL: {api_url}")
    return True

def main():
    """Main function"""
    print("🔧 Frontend Connection Fix Tool")
    print("=" * 40)
    
    print("\nThis script will help fix the frontend connection to the backend.")
    print("\nChoose the correct API URL based on your setup:")
    print("1. Same machine deployment (recommended): http://localhost:8000")
    print("2. External access: http://YOUR_EC2_PUBLIC_IP:8000")
    print("3. Custom URL")
    
    choice = input("\nEnter your choice (1, 2, or 3): ").strip()
    
    if choice == "1":
        api_url = "http://localhost:8000"
    elif choice == "2":
        ec2_ip = input("Enter your EC2 public IP: ").strip()
        api_url = f"http://{ec2_ip}:8000"
    elif choice == "3":
        api_url = input("Enter custom API URL: ").strip()
    else:
        print("❌ Invalid choice")
        return
    
    print(f"\n🔧 Updating configuration with: {api_url}")
    
    if update_config_file(api_url):
        print("\n✅ Configuration updated successfully!")
        print("\n📋 Next steps:")
        print("1. Refresh your browser page")
        print("2. Check the mission log for connection status")
        print("3. Try clicking the Launch Rocket button")
        print("\nIf it still doesn't work:")
        print("- Check that your FastAPI backend is running on the correct port")
        print("- Verify the backend is accessible: curl http://localhost:8000/status")
    else:
        print("❌ Failed to update configuration")

if __name__ == "__main__":
    main()
