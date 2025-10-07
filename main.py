from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict
import sqlite3
import uvicorn
from datetime import datetime

app = FastAPI(title="Rocket Control System", version="1.0.0")

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database setup
def init_db():
    conn = sqlite3.connect('rocket_control.db')
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS rocket_states (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rocket_launched BOOLEAN DEFAULT FALSE,
            payload_deployed BOOLEAN DEFAULT FALSE,
            diagnostics_running BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Insert initial state if no records exist
    cursor.execute('SELECT COUNT(*) FROM rocket_states')
    if cursor.fetchone()[0] == 0:
        cursor.execute('INSERT INTO rocket_states (rocket_launched, payload_deployed, diagnostics_running) VALUES (FALSE, FALSE, FALSE)')
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

# Pydantic models
class RocketStatus(BaseModel):
    rocket_launched: bool
    payload_deployed: bool
    diagnostics_running: bool

class StatusResponse(BaseModel):
    status: str
    message: str
    rocket_launched: bool
    payload_deployed: bool
    diagnostics_running: bool

def get_current_state():
    conn = sqlite3.connect('rocket_control.db')
    cursor = conn.cursor()
    cursor.execute('SELECT rocket_launched, payload_deployed, diagnostics_running FROM rocket_states ORDER BY id DESC LIMIT 1')
    result = cursor.fetchone()
    conn.close()
    
    if result:
        return {
            'rocket_launched': bool(result[0]),
            'payload_deployed': bool(result[1]),
            'diagnostics_running': bool(result[2])
        }
    return {'rocket_launched': False, 'payload_deployed': False, 'diagnostics_running': False}

def update_state(rocket_launched=None, payload_deployed=None, diagnostics_running=None):
    conn = sqlite3.connect('rocket_control.db')
    cursor = conn.cursor()
    
    current_state = get_current_state()
    
    # Update only the specified fields
    new_rocket_launched = rocket_launched if rocket_launched is not None else current_state['rocket_launched']
    new_payload_deployed = payload_deployed if payload_deployed is not None else current_state['payload_deployed']
    new_diagnostics_running = diagnostics_running if diagnostics_running is not None else current_state['diagnostics_running']
    
    cursor.execute('''
        UPDATE rocket_states 
        SET rocket_launched = ?, payload_deployed = ?, diagnostics_running = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = (SELECT MAX(id) FROM rocket_states)
    ''', (new_rocket_launched, new_payload_deployed, new_diagnostics_running))
    
    conn.commit()
    conn.close()

@app.get("/")
async def root():
    return {"message": "Rocket Control System API"}

@app.get("/status", response_model=StatusResponse)
async def get_status():
    """Get current status of all systems"""
    state = get_current_state()
    return StatusResponse(
        status="success",
        message="Current system status retrieved",
        **state
    )

@app.post("/launch-rocket", response_model=StatusResponse)
async def launch_rocket():
    """Launch the rocket"""
    try:
        update_state(rocket_launched=True)
        state = get_current_state()
        return StatusResponse(
            status="success",
            message="Rocket launched successfully! 🚀",
            **state
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to launch rocket: {str(e)}")

@app.post("/deploy-payload", response_model=StatusResponse)
async def deploy_payload():
    """Deploy payload (only available after rocket launch)"""
    current_state = get_current_state()
    
    if not current_state['rocket_launched']:
        raise HTTPException(
            status_code=400, 
            detail="Cannot deploy payload: Rocket must be launched first!"
        )
    
    try:
        update_state(payload_deployed=True)
        state = get_current_state()
        return StatusResponse(
            status="success",
            message="Payload deployed successfully in space! 🛰️",
            **state
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to deploy payload: {str(e)}")

@app.post("/satellite-diagnostics", response_model=StatusResponse)
async def run_diagnostics():
    """Run satellite diagnostics"""
    try:
        update_state(diagnostics_running=True)
        state = get_current_state()
        return StatusResponse(
            status="success",
            message="Diagnostics is running! 🔍",
            **state
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to run diagnostics: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
