"""Main Application Entry Point."""

import uvicorn
from fastapi import FastAPI
from app.api import router

# Create FastAPI app instance
app = FastAPI()

# Include API router with all endpoints
app.include_router(router)

# Start the FastAPI server with auto-reload for development
# !!! DO NOT MODIFY THIS BLOCK !!!
if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
