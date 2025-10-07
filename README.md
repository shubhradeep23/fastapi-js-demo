# 🚀 Rocket Control System

A 3-tier web application featuring a JavaScript/HTML/CSS frontend, Python FastAPI backend, and SQLite database for mission control operations.

## 🌟 Features

- **Launch Rocket**: Initiate rocket launch sequence
- **Deploy Payload**: Deploy payload in space (only available after successful rocket launch)
- **Satellite Diagnostics**: Run comprehensive satellite diagnostics
- **Real-time Status Updates**: Live status indicators and mission logs
- **Retro UI Design**: Vibrant colors and futuristic styling
- **Responsive Design**: Works on desktop and mobile devices

## 🏗️ Architecture

- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Backend**: Python FastAPI
- **Database**: SQLite
- **Styling**: Custom CSS with retro-futuristic design

## 📋 Prerequisites

### Windows Development Machine

1. **Python 3.8+**
   ```powershell
   # Check Python version
   python --version
   
   # If not installed, download from https://python.org
   # Make sure to check "Add Python to PATH" during installation
   ```

2. **pip** (usually comes with Python)
   ```powershell
   # Check pip version
   pip --version
   ```

3. **Web Browser** (Chrome, Firefox, Edge, or Safari)

### Linux Development Machine

1. **Python 3.8+**
   ```bash
   # Ubuntu/Debian
   sudo apt update
   sudo apt install python3 python3-pip python3-venv
   
   # CentOS/RHEL/Fedora
   sudo yum install python3 python3-pip
   # or for newer versions
   sudo dnf install python3 python3-pip
   ```

2. **Web Browser** (Chrome, Firefox, or any modern browser)

## 🚀 Installation & Setup

### Step 1: Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd fastapi-js-demo

# Or download and extract the ZIP file
```

### Step 2: Set Up Python Environment

#### Windows:
```powershell
# Navigate to project directory
cd fastapi-js-demo

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### Linux:
```bash
# Navigate to project directory
cd fastapi-js-demo

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Verify Installation

```bash
# Check if FastAPI is installed correctly
python -c "import fastapi; print('FastAPI installed successfully')"

# Check if uvicorn is available
uvicorn --version
```

## 🎮 Running the Application

### Step 1: Start the FastAPI Backend

#### Windows:
```powershell
# Make sure virtual environment is activated
venv\Scripts\activate

# Start the server
python main.py
# OR
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

#### Linux:
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Start the server
python main.py
# OR
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

You should see output like:
```
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

### Step 2: Open the Frontend

1. Open your web browser
2. Navigate to: `file:///path/to/your/project/index.html`
   - **Windows**: `file:///C:/Users/YourName/Documents/fastapi-js-demo/index.html`
   - **Linux**: `file:///home/username/fastapi-js-demo/index.html`
3. Or use a local web server:
   ```bash
   # Python 3 simple server (in project directory)
   python -m http.server 3000
   # Then visit: http://localhost:3000
   ```

### Step 3: Test the Application

1. **Launch Rocket**: Click the "LAUNCH ROCKET" button
   - Status should change from red "Rocket ready for launch" to green "Rocket launched successfully"
   - "DEPLOY PAYLOAD" button should become enabled

2. **Deploy Payload**: Click the "DEPLOY PAYLOAD" button (only after rocket launch)
   - Status should change from red "Payload yet to be deployed" to green "Payload has been deployed successfully in space"

3. **Satellite Diagnostics**: Click the "SATELLITE DIAGNOSTICS" button
   - Status should change from red "Satellite Diagnostics" to green "Diagnostics is running"

## 🔧 API Endpoints

The FastAPI backend provides the following endpoints:

- `GET /` - Root endpoint
- `GET /status` - Get current system status
- `POST /launch-rocket` - Launch the rocket
- `POST /deploy-payload` - Deploy payload (requires rocket to be launched)
- `POST /satellite-diagnostics` - Run satellite diagnostics

### API Documentation

Once the server is running, visit:
- **Interactive API Docs**: http://localhost:8000/docs
- **ReDoc Documentation**: http://localhost:8000/redoc

## 🗄️ Database

The application uses SQLite database (`rocket_control.db`) which is automatically created when you first run the application. The database stores:

- Rocket launch status
- Payload deployment status
- Diagnostics running status
- Timestamps for all operations

## 🎨 Customization

### Changing Colors
Edit `styles.css` to modify the color scheme:
- Primary colors: `#ff6b6b` (red), `#4ecdc4` (teal), `#45b7d1` (blue)
- Background: Dark gradient with animated effects

### Adding New Features
1. Add new API endpoints in `main.py`
2. Update the frontend in `index.html` and `script.js`
3. Modify the database schema if needed

## 🐛 Troubleshooting

### Common Issues

1. **"Module not found" error**
   ```bash
   # Make sure virtual environment is activated
   source venv/bin/activate  # Linux
   venv\Scripts\activate     # Windows
   ```

2. **Port 8000 already in use**
   ```bash
   # Use a different port
   uvicorn main:app --host 0.0.0.0 --port 8001 --reload
   # Then update API_BASE_URL in script.js
   ```

3. **CORS errors in browser**
   - The FastAPI server includes CORS middleware
   - Make sure you're accessing the HTML file through a web server, not directly

4. **Database errors**
   - Delete `rocket_control.db` file and restart the server
   - The database will be recreated automatically

### Logs and Debugging

- Check the browser console (F12) for JavaScript errors
- Check the terminal where FastAPI is running for backend errors
- The application includes a mission log panel for real-time status updates

## 🚀 Deployment

### Production Deployment

1. **Install production dependencies**:
   ```bash
   pip install gunicorn
   ```

2. **Run with Gunicorn**:
   ```bash
   gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
   ```

3. **Use a reverse proxy** (nginx) for serving static files and API requests

### Docker Deployment

Create a `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Review the browser console for errors
3. Check the FastAPI server logs
4. Create an issue in the repository

---

**Happy Mission Control! 🚀**
