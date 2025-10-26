# celery_app/tasks.py
# This file contains the Celery app instance and all task definitions.
# It now reads the REDIS_HOST from the environment.

import logging
import os
from celery import Celery

# Set up logging for the Celery worker
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Get the Redis host from the environment
redis_host = os.environ.get('REDIS_HOST')

# Initialize Celery app with the dynamic Redis host
celery_app = Celery(
    'tasks',
    broker=f'redis://{redis_host}:6379/0',
    backend=f'redis://{redis_host}:6379/0'
)

# Example of a simple Celery task
@celery_app.task(name='tasks.process_log')
def process_log(log_packet):
    """
    A Celery task to process the log packet.
    This function is where the actual business logic for handling logs would go.
    """
    try:
        logging.info(f"Processing log packet in Celery worker: {log_packet}")
        # In a real-world scenario, you might:
        # 1. Store the log in a database (e.g., MongoDB, PostgreSQL)
        # 2. Forward the log to a log aggregation service (e.g., Elasticsearch, Splunk)
        # 3. Perform some data analysis or transformation
        print(f"✅ Successfully processed log: {log_packet['message']}")
    except Exception as e:
        # Add robust error handling
        logging.error(f"Failed to process log packet: {e}")