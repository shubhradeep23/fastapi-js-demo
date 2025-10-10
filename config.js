// Configuration file for Rocket Control System
// You can modify these settings to customize the application

const CONFIG = {
    // API Configuration
    // Set this to your EC2 instance's public IP or domain name
    // Example: 'http://your-ec2-ip:8000' or 'http://your-domain.com:8000'
    // For same-machine deployment, use 'http://localhost:8000'
    API_BASE_URL: null, // null = auto-detect, or set a specific URL
    
    // Connection settings
    CONNECTION_TIMEOUT: 10000, // 10 seconds
    RETRY_ATTEMPTS: 3,
    
    // UI settings
    LOG_MAX_ENTRIES: 100,
    STATUS_CHECK_INTERVAL: 30000, // 30 seconds
};

// Export for use in other files
if (typeof module !== 'undefined' && module.exports) {
    module.exports = CONFIG;
}
