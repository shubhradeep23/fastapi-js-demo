# 🚀 EC2 Deployment Guide

## Quick Fix for Connection Issues

The main issue you're experiencing is that the frontend is trying to connect to `localhost:8000`, but on EC2, it needs to connect to your EC2 instance's public IP address.

### ✅ Solution Applied

I've updated the JavaScript code to automatically detect whether you're running locally or on EC2:

- **Local development**: Uses `http://localhost:8000`
- **EC2 deployment**: Automatically uses your EC2 instance's IP address

### 🔧 Manual Configuration (if needed)

If the auto-detection doesn't work, you can manually set the API URL:

1. Edit `config.js`
2. Change this line:
   ```javascript
   API_BASE_URL: null, // null = auto-detect, or set a specific URL
   ```
   To:
   ```javascript
   API_BASE_URL: 'http://YOUR_EC2_IP:8000', // Replace YOUR_EC2_IP with your actual IP
   ```

### 🌐 EC2 Security Group Configuration

Make sure your EC2 security group allows inbound traffic on port 8000:

1. Go to EC2 Console → Security Groups
2. Select your instance's security group
3. Add inbound rule:
   - Type: Custom TCP
   - Port: 8000
   - Source: 0.0.0.0/0 (or restrict to your IP for security)

### 🚀 Starting the Server on EC2

```bash
# On your EC2 instance
cd /path/to/your/project
python3 main.py

# Or with uvicorn directly
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### 🔍 Testing the Connection

1. **Test API directly**: Visit `http://YOUR_EC2_IP:8000/docs`
2. **Test status endpoint**: Visit `http://YOUR_EC2_IP:8000/status`
3. **Check frontend**: Open your HTML file in browser

### 🐛 Debugging Steps

If buttons still don't work:

1. **Check browser console** (F12 → Console tab)
2. **Look for the API URL** in the mission log
3. **Test API endpoints manually** using the FastAPI docs page
4. **Verify security groups** allow port 8000
5. **Check EC2 instance firewall** (if any)

### 📝 Common Issues

1. **CORS errors**: The FastAPI server includes CORS middleware, so this shouldn't be an issue
2. **Port not accessible**: Check security groups and EC2 instance firewall
3. **Wrong IP address**: Make sure you're using the public IP, not private IP
4. **HTTPS vs HTTP**: Make sure both frontend and backend use the same protocol

### 🔧 Advanced Configuration

For production deployment, consider:

1. **Use HTTPS**: Set up SSL certificates
2. **Use a reverse proxy**: Nginx or Apache
3. **Use environment variables**: For different deployment environments
4. **Use a process manager**: PM2 or systemd for auto-restart

### 📞 Need Help?

Check the browser console and mission log for detailed error messages. The updated code now shows exactly which URL it's trying to connect to.
