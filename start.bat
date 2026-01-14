@echo off
REM N8N Local Environment - Start Script (Windows)
REM This script starts the n8n environment with Docker Compose

echo Starting N8N local environment...
echo ==================================

REM Check if Docker is running
docker info >nul 2>&1
if errorlevel 1 (
    echo ERROR: Docker is not running. Please start Docker Desktop.
    pause
    exit /b 1
)

REM Check if docker-compose is available
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: docker-compose is not installed. Please install Docker Desktop with Compose.
    pause
    exit /b 1
)

REM Create necessary directories
if not exist workflows mkdir workflows
if not exist credentials mkdir credentials
if not exist logs mkdir logs

echo Creating volumes and networks...
docker-compose up -d

echo.
echo N8N is starting...
echo ==================================
echo Waiting for services to be healthy...
timeout /t 10 /nobreak

echo.
echo ✓ Services started!
echo ==================================
echo.
echo Access N8N at: http://localhost:5678
echo.
echo Database: PostgreSQL
echo   Host: localhost:5432
echo   User: n8n
echo   Password: n8n_password
echo.
echo Redis: localhost:6379
echo.
echo Logs: docker-compose logs -f
echo Stop: run stop.bat or docker-compose down
echo.
pause
