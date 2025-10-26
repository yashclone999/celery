# app/main.py
# The FastAPI application that handles web requests.
# It now reads the REDIS_HOST from the environment.

import logging
import os
from fastapi import FastAPI
from pydantic import BaseModel, Field

# Import the Celery app and task from the separate celery_app module
from celery_app.tasks import process_log

# Set up logging for the FastAPI app
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Initialize FastAPI app
app = FastAPI(
    title="Log Ingestion Service",
    description="A service to ingest JSON log packets and process them asynchronously.",
)

# Pydantic model for the log packet data
class LogPacket(BaseModel):
    """
    Represents a single log packet containing a timestamp and a message.
    """
    timestamp: str = Field(..., description="Timestamp of the log entry.")
    message: str = Field(..., description="The log message content.")

@app.post("/log-packet", status_code=202)
def receive_log_packet(packet: LogPacket):
    """
    Receives a JSON log packet and sends it to the Celery task queue.
    This endpoint returns immediately without waiting for the task to complete.
    """
    logging.info(f"Received log packet: {packet.model_dump()}")
    # Send the log packet to the Celery task for asynchronous processing
    process_log.delay(packet.model_dump())
    return {"status": "success", "message": "Log packet received and queued for processing"}