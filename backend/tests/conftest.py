import pytest
import threading
import time
import uvicorn
from app.main import app

# Define a fixture to start the server
@pytest.fixture(scope="session")
def api_server():
    """Starts the FastAPI server in a separate thread for E2E tests."""
    port = 8001;
    host = "127.0.0.1"
    
    def run_server():
        uvicorn.run(app, host=host, port=port, log_level="error")
        
    t = threading.Thread(target=run_server, daemon=True)
    t.start()
    
    # Wait a bit for server to start
    time.sleep(1)
    
    yield f"http://{host}:{port}"
    # Daemon thread dies when main process exits
