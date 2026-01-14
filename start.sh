#!/bin/bash

# N8N Local Environment - Start Script
# This script starts the n8n environment with Docker Compose

echo "Starting N8N local environment..."
echo "=================================="

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "ERROR: Docker is not running. Please start Docker Desktop."
    exit 1
fi

# Check if docker-compose is available
if ! command -v docker-compose &> /dev/null; then
    echo "ERROR: docker-compose is not installed. Please install Docker Desktop with Compose."
    exit 1
fi

# Create necessary directories
mkdir -p workflows credentials logs

echo "Creating volumes and networks..."
docker-compose up -d

echo ""
echo "N8N is starting..."
echo "=================================="
echo "Waiting for services to be healthy..."
sleep 10

echo ""
echo "✓ Services started!"
echo "=================================="
echo ""
echo "Access N8N at: http://localhost:5678"
echo ""
echo "Database: PostgreSQL"
echo "  Host: localhost:5432"
echo "  User: n8n"
echo "  Password: n8n_password"
echo ""
echo "Redis: localhost:6379"
echo ""
echo "Logs: docker-compose logs -f"
echo "Stop: run ./stop.sh or docker-compose down"
echo ""
