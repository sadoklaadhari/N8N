#!/usr/bin/env powershell
# Instagram N8N Workflow Setup Script
# This script helps you configure the Instagram workflow in N8N

param(
    [string]$AccessToken = "",
    [string]$BusinessAccountId = "",
    [string]$FriendUserId = "",
    [string]$FriendUsername = ""
)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Instagram N8N Workflow Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# If parameters not provided, prompt user
if ([string]::IsNullOrWhiteSpace($AccessToken)) {
    Write-Host "Step 1: Get Your Instagram Access Token" -ForegroundColor Yellow
    Write-Host "==========================================" -ForegroundColor Yellow
    Write-Host "1. Go to: https://developers.facebook.com/tools/explorer/" -ForegroundColor Gray
    Write-Host "2. Select your app from dropdown (top-right)"
    Write-Host "3. Click 'Get Token' button"
    Write-Host "4. Accept permissions (instagram_business_browse_feed, instagram_business_manage_messages)"
    Write-Host "5. Copy the access token below"
    Write-Host ""
    $AccessToken = Read-Host "Enter your Instagram Access Token"
    Write-Host ""
}

if ([string]::IsNullOrWhiteSpace($BusinessAccountId)) {
    Write-Host "Step 2: Get Your Business Account ID" -ForegroundColor Yellow
    Write-Host "=====================================" -ForegroundColor Yellow
    Write-Host "1. Go to: https://developers.facebook.com/tools/explorer/"
    Write-Host "2. Run this query: GET /me?fields=instagram_business_account"
    Write-Host "3. Copy the 'id' value from response"
    Write-Host ""
    $BusinessAccountId = Read-Host "Enter your Instagram Business Account ID"
    Write-Host ""
}

if ([string]::IsNullOrWhiteSpace($FriendUserId)) {
    Write-Host "Step 3: Get Your Friend's User ID" -ForegroundColor Yellow
    Write-Host "==================================" -ForegroundColor Yellow
    Write-Host "Option A: Use Graph API"
    Write-Host "1. Go to: https://developers.facebook.com/tools/explorer/"
    Write-Host "2. Run: GET /{friend_username}?fields=id"
    Write-Host ""
    Write-Host "Option B: Find on Instagram profile (harder)"
    Write-Host ""
    $FriendUsername = Read-Host "Enter your friend's Instagram username (optional)"
    $FriendUserId = Read-Host "Enter your friend's Instagram User ID"
    Write-Host ""
}

# Validate inputs
if ([string]::IsNullOrWhiteSpace($AccessToken) -or 
    [string]::IsNullOrWhiteSpace($BusinessAccountId) -or 
    [string]::IsNullOrWhiteSpace($FriendUserId)) {
    Write-Host "Error: Missing required credentials!" -ForegroundColor Red
    exit 1
}

Write-Host "Step 4: Configuring N8N Environment Variables" -ForegroundColor Yellow
Write-Host "==============================================" -ForegroundColor Yellow
Write-Host ""

# N8N API endpoint
$N8N_API = "http://localhost:5678/api"
$N8N_AUTH_HEADER = @{}

# Try to get N8N version
Write-Host "Checking N8N connection..." -ForegroundColor Cyan
try {
    $response = Invoke-WebRequest -Uri "$N8N_API/version" -ErrorAction Stop
    Write-Host "✓ Connected to N8N" -ForegroundColor Green
    Write-Host ""
} catch {
    Write-Host "✗ Cannot connect to N8N at http://localhost:5678" -ForegroundColor Red
    Write-Host "Make sure N8N is running!" -ForegroundColor Yellow
    exit 1
}

# Create .env file
Write-Host "Creating .env file..." -ForegroundColor Cyan
$envContent = @"
# Instagram Workflow Environment Variables
# Created on: $(Get-Date)

INSTAGRAM_ACCESS_TOKEN=$AccessToken
INSTAGRAM_BUSINESS_ACCOUNT_ID=$BusinessAccountId
INSTAGRAM_FRIEND_USER_ID=$FriendUserId
INSTAGRAM_FRIEND_USERNAME=$FriendUsername
NODE_ENV=production
"@

$envPath = "$(Get-Location)\.env"
Set-Content -Path $envPath -Value $envContent -Force
Write-Host "✓ .env file created at: $envPath" -ForegroundColor Green
Write-Host ""

# Create credentials JSON
Write-Host "Creating credentials file..." -ForegroundColor Cyan
$credentialsContent = @{
    "instagramAuth" = @{
        "type" = "httpHeaderAuth"
        "data" = @{
            "name" = "Instagram API"
            "authorizationHeader" = "Bearer $AccessToken"
        }
    }
} | ConvertTo-Json -Depth 10

$credPath = "$(Get-Location)\credentials\instagram_credentials.json"
$credDir = "$(Get-Location)\credentials"

if (-not (Test-Path $credDir)) {
    New-Item -ItemType Directory -Path $credDir -Force | Out-Null
}

Set-Content -Path $credPath -Value $credentialsContent -Force
Write-Host "✓ Credentials file created at: $credPath" -ForegroundColor Green
Write-Host ""

Write-Host "========================================" -ForegroundColor Green
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host "1. Open N8N at http://localhost:5678" -ForegroundColor Gray
Write-Host "2. Go to Settings → Environment Variables" -ForegroundColor Gray
Write-Host "3. Add these variables:" -ForegroundColor Gray
Write-Host "   - INSTAGRAM_ACCESS_TOKEN" -ForegroundColor Gray
Write-Host "   - INSTAGRAM_BUSINESS_ACCOUNT_ID" -ForegroundColor Gray
Write-Host "   - INSTAGRAM_FRIEND_USER_ID" -ForegroundColor Gray
Write-Host ""
Write-Host "4. Click Workflows → Import from File" -ForegroundColor Gray
Write-Host "5. Select Instagram_Advanced_Chat.json" -ForegroundColor Gray
Write-Host ""
Write-Host "6. Click 'Execute Workflow' to test" -ForegroundColor Gray
Write-Host ""
Write-Host "Credentials saved:" -ForegroundColor Cyan
Write-Host "  Access Token: $($AccessToken.Substring(0, 10))..." -ForegroundColor Gray
Write-Host "  Business Account: $BusinessAccountId" -ForegroundColor Gray
Write-Host "  Friend User ID: $FriendUserId" -ForegroundColor Gray
Write-Host ""
