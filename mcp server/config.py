"""
Configuration for Rocket Control System MCP Server
"""

# Default configuration
DEFAULT_CONFIG = {
    # Backend API configuration
    "backend_url": "http://localhost:8000",
    "backend_timeout": 30.0,
    
    # MCP Server configuration
    "server_host": "0.0.0.0",
    "server_port": 8001,
    
    # Logging configuration
    "log_level": "INFO",
    "log_format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    
    # Health check configuration
    "health_check_interval": 30,  # seconds
    "health_check_timeout": 5.0,  # seconds
}

# Environment variable mappings
ENV_VAR_MAPPING = {
    "ROCKET_BACKEND_URL": "backend_url",
    "ROCKET_MCP_HOST": "server_host", 
    "ROCKET_MCP_PORT": "server_port",
    "ROCKET_LOG_LEVEL": "log_level",
}

def load_config():
    """Load configuration from environment variables and defaults."""
    import os
    config = DEFAULT_CONFIG.copy()
    
    for env_var, config_key in ENV_VAR_MAPPING.items():
        value = os.getenv(env_var)
        if value is not None:
            # Convert port to int if needed
            if config_key == "server_port":
                config[config_key] = int(value)
            else:
                config[config_key] = value
    
    return config
