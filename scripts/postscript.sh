#!/bin/bash

set -e

APP_DIR=/home/ec2-user/fastapi-app

echo "Starting post deployment..."

cd $APP_DIR

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
fi

# Activate virtual environment
source .venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

pkill -f "uvicorn" || true

nohup .venv/bin/uvicorn main:app \
    --host 0.0.0.0 \
    --port 8000 \
    > uvicorn.log 2>&1 &

echo "Deployment completed successfully."