@echo off
REM N8N Local Environment - Stop Script (Windows)
REM This script stops the n8n environment

echo Stopping N8N local environment...

docker-compose down

echo ✓ N8N environment stopped
echo.
echo To remove all data volumes, run:
echo   docker-compose down -v
echo.
pause
