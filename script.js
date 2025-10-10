// API Configuration - Auto-detect the correct API URL
const API_BASE_URL = (() => {
    // Check if config file specifies a URL
    if (typeof CONFIG !== 'undefined' && CONFIG.API_BASE_URL) {
        return CONFIG.API_BASE_URL;
    }
    
    // If we're accessing the page via HTTP/HTTPS (like on EC2)
    if (window.location.protocol === 'http:' || window.location.protocol === 'https:') {
        // Check if we're accessing from the same machine (localhost or 127.0.0.1)
        if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
            return 'http://localhost:8000';
        }
        // If accessing from external IP, use the same host
        return `${window.location.protocol}//${window.location.hostname}:8000`;
    }
    // If accessing via file:// (local development), use localhost
    return 'http://localhost:8000';
})();

// DOM Elements
const elements = {
    rocketStatus: document.getElementById('rocket-status'),
    payloadStatus: document.getElementById('payload-status'),
    diagnosticsStatus: document.getElementById('diagnostics-status'),
    launchRocketBtn: document.getElementById('launch-rocket-btn'),
    deployPayloadBtn: document.getElementById('deploy-payload-btn'),
    satelliteDiagnosticsBtn: document.getElementById('satellite-diagnostics-btn'),
    rocketIndicator: document.getElementById('rocket-indicator'),
    payloadIndicator: document.getElementById('payload-indicator'),
    diagnosticsIndicator: document.getElementById('diagnostics-indicator'),
    logContainer: document.getElementById('log-container')
};

// State management
let currentState = {
    rocket_launched: false,
    payload_deployed: false,
    diagnostics_running: false
};

// Utility functions
function addLogEntry(message, type = 'info') {
    const logEntry = document.createElement('div');
    logEntry.className = `log-entry ${type}`;
    logEntry.textContent = `[${new Date().toLocaleTimeString()}] ${message}`;
    elements.logContainer.appendChild(logEntry);
    elements.logContainer.scrollTop = elements.logContainer.scrollHeight;
}

function updateStatusLabel(element, text, isSuccess = false) {
    const statusText = element.querySelector('.status-text');
    statusText.textContent = text;
    statusText.className = `status-text ${isSuccess ? 'success' : 'ready'}`;
}

function updateIndicator(element, isActive = false) {
    element.className = `status-indicator ${isActive ? 'active' : ''}`;
}

function updateButtonState(button, isEnabled = true) {
    button.disabled = !isEnabled;
    button.classList.toggle('disabled', !isEnabled);
}

// API functions
async function makeAPICall(endpoint, method = 'POST') {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            method: method,
            headers: {
                'Content-Type': 'application/json',
            },
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.error('API call failed:', error);
        throw error;
    }
}

async function fetchCurrentStatus() {
    try {
        const response = await makeAPICall('/status', 'GET');
        currentState = {
            rocket_launched: response.rocket_launched,
            payload_deployed: response.payload_deployed,
            diagnostics_running: response.diagnostics_running
        };
        updateUI();
        return response;
    } catch (error) {
        addLogEntry(`Failed to fetch status: ${error.message}`, 'error');
        throw error;
    }
}

// UI update functions
function updateUI() {
    // Update rocket status
    if (currentState.rocket_launched) {
        updateStatusLabel(elements.rocketStatus, 'Rocket launched successfully', true);
        updateIndicator(elements.rocketIndicator, true);
        updateButtonState(elements.deployPayloadBtn, true); // Enable payload button
    } else {
        updateStatusLabel(elements.rocketStatus, 'Rocket ready for launch', false);
        updateIndicator(elements.rocketIndicator, false);
        updateButtonState(elements.deployPayloadBtn, false); // Disable payload button
    }

    // Update payload status
    if (currentState.payload_deployed) {
        updateStatusLabel(elements.payloadStatus, 'Payload has been deployed successfully in space', true);
        updateIndicator(elements.payloadIndicator, true);
    } else {
        updateStatusLabel(elements.payloadStatus, 'Payload yet to be deployed', false);
        updateIndicator(elements.payloadIndicator, false);
    }

    // Update diagnostics status
    if (currentState.diagnostics_running) {
        updateStatusLabel(elements.diagnosticsStatus, 'Diagnostics is running', true);
        updateIndicator(elements.diagnosticsIndicator, true);
    } else {
        updateStatusLabel(elements.diagnosticsStatus, 'Satellite Diagnostics', false);
        updateIndicator(elements.diagnosticsIndicator, false);
    }
}

// Event handlers
async function handleLaunchRocket() {
    try {
        elements.launchRocketBtn.disabled = true;
        elements.launchRocketBtn.textContent = 'LAUNCHING...';
        addLogEntry('Initiating rocket launch sequence...', 'info');

        const response = await makeAPICall('/launch-rocket');
        
        currentState.rocket_launched = response.rocket_launched;
        updateUI();
        
        addLogEntry(response.message, 'success');
        addLogEntry('Rocket launch successful! Payload deployment now available.', 'success');
    } catch (error) {
        addLogEntry(`Rocket launch failed: ${error.message}`, 'error');
    } finally {
        elements.launchRocketBtn.disabled = false;
        elements.launchRocketBtn.textContent = 'LAUNCH ROCKET';
    }
}

async function handleDeployPayload() {
    try {
        elements.deployPayloadBtn.disabled = true;
        elements.deployPayloadBtn.textContent = 'DEPLOYING...';
        addLogEntry('Initiating payload deployment sequence...', 'info');

        const response = await makeAPICall('/deploy-payload');
        
        currentState.payload_deployed = response.payload_deployed;
        updateUI();
        
        addLogEntry(response.message, 'success');
    } catch (error) {
        addLogEntry(`Payload deployment failed: ${error.message}`, 'error');
    } finally {
        elements.deployPayloadBtn.disabled = false;
        elements.deployPayloadBtn.textContent = 'DEPLOY PAYLOAD';
    }
}

async function handleSatelliteDiagnostics() {
    try {
        elements.satelliteDiagnosticsBtn.disabled = true;
        elements.satelliteDiagnosticsBtn.textContent = 'RUNNING...';
        addLogEntry('Starting satellite diagnostics...', 'info');

        const response = await makeAPICall('/satellite-diagnostics');
        
        currentState.diagnostics_running = response.diagnostics_running;
        updateUI();
        
        addLogEntry(response.message, 'success');
    } catch (error) {
        addLogEntry(`Diagnostics failed: ${error.message}`, 'error');
    } finally {
        elements.satelliteDiagnosticsBtn.disabled = false;
        elements.satelliteDiagnosticsBtn.textContent = 'SATELLITE DIAGNOSTICS';
    }
}

// Event listeners
elements.launchRocketBtn.addEventListener('click', handleLaunchRocket);
elements.deployPayloadBtn.addEventListener('click', handleDeployPayload);
elements.satelliteDiagnosticsBtn.addEventListener('click', handleSatelliteDiagnostics);

// Initialize application
async function initializeApp() {
    addLogEntry('Rocket Control System initialized', 'info');
    addLogEntry(`Current URL: ${window.location.href}`, 'info');
    addLogEntry(`Hostname: ${window.location.hostname}`, 'info');
    addLogEntry(`Protocol: ${window.location.protocol}`, 'info');
    addLogEntry(`Connecting to mission control at: ${API_BASE_URL}`, 'info');
    
    try {
        await fetchCurrentStatus();
        addLogEntry('Connected to mission control. All systems ready.', 'success');
    } catch (error) {
        addLogEntry('Warning: Could not connect to mission control. Some features may be unavailable.', 'error');
        addLogEntry(`Make sure the FastAPI server is running on ${API_BASE_URL}`, 'error');
        addLogEntry('Check EC2 security groups allow inbound traffic on port 8000', 'error');
        addLogEntry(`Error details: ${error.message}`, 'error');
    }
}

// Add some visual effects
function addVisualEffects() {
    // Add click effects to buttons
    document.querySelectorAll('.control-button').forEach(button => {
        button.addEventListener('click', function() {
            this.style.transform = 'scale(0.95)';
            setTimeout(() => {
                this.style.transform = '';
            }, 150);
        });
    });

    // Add hover sound effects (visual feedback)
    document.querySelectorAll('.control-button').forEach(button => {
        button.addEventListener('mouseenter', function() {
            if (!this.disabled) {
                this.style.boxShadow = '0 8px 25px rgba(78, 205, 196, 0.4)';
            }
        });
        
        button.addEventListener('mouseleave', function() {
            this.style.boxShadow = '';
        });
    });
}

// Start the application
document.addEventListener('DOMContentLoaded', () => {
    initializeApp();
    addVisualEffects();
});

// Add keyboard shortcuts for accessibility
document.addEventListener('keydown', (event) => {
    if (event.ctrlKey || event.metaKey) {
        switch(event.key) {
            case '1':
                event.preventDefault();
                if (!elements.launchRocketBtn.disabled) {
                    handleLaunchRocket();
                }
                break;
            case '2':
                event.preventDefault();
                if (!elements.deployPayloadBtn.disabled) {
                    handleDeployPayload();
                }
                break;
            case '3':
                event.preventDefault();
                if (!elements.satelliteDiagnosticsBtn.disabled) {
                    handleSatelliteDiagnostics();
                }
                break;
        }
    }
});

// Add connection status indicator
function checkConnectionStatus() {
    fetch(`${API_BASE_URL}/status`)
        .then(response => {
            if (response.ok) {
                document.body.classList.remove('disconnected');
                document.body.classList.add('connected');
            } else {
                document.body.classList.remove('connected');
                document.body.classList.add('disconnected');
            }
        })
        .catch((error) => {
            document.body.classList.remove('connected');
            document.body.classList.add('disconnected');
            console.log('Connection check failed:', error);
        });
}

// Check connection status every 30 seconds
setInterval(checkConnectionStatus, 30000);

// Initial connection check
checkConnectionStatus();
