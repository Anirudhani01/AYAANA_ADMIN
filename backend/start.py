#!/usr/bin/env python3
"""
Startup script for the E-commerce Admin Backend
"""
import uvicorn

if __name__ == "__main__":
    print("Starting E-commerce Admin Backend...")
    print("Backend will be available at: http://localhost:8000")
    print("API documentation at: http://localhost:8000/docs")
    print("Press Ctrl+C to stop the server")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
