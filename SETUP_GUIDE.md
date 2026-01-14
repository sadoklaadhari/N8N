# 🚀 Instagram Workflow - Complete Setup Guide

## Overview
This guide walks you through setting up an automated Instagram messaging workflow that allows you to send and manage messages with your friend using N8N.

---

## 📋 Prerequisites
- N8N running locally (already running at http://localhost:5678)
- Meta/Facebook Business Account
- Instagram Business or Creator Account
- Internet connection

---

## Step 1: Create Instagram API Credentials

### 1.1 Create a Meta App

1. Go to **https://developers.facebook.com/**
2. Click **"My Apps"** (top right)
3. Click **"Create App"**
4. Select **"Business"** type
5. Fill in:
   - **App Name:** `Instagram Chat Bot`
   - **App Contact Email:** Your email
   - **App Purpose:** Choose "Manage business integrations"
6. Click **Create App**

### 1.2 Add Instagram Graph API Product

1. In your app dashboard, click **"Add Product"**
2. Find **"Instagram Graph API"** and click **"Set Up"**
3. You'll see the Instagram Graph API is now added

### 1.3 Generate Access Token

1. Go to **Settings → Basic**
   - Save your **App ID** and **App Secret** somewhere safe

2. Get User Access Token:
   - Go to **Tools → Graph API Explorer** (https://developers.facebook.com/tools/explorer/)
   - In top-right dropdown, select your app
   - Click **"Generate Access Token"** button
   - Accept the required permissions:
     - ✓ `instagram_business_browse_feed`
     - ✓ `instagram_business_manage_messages`
     - ✓ `pages_manage_messages`
   - **Copy the entire token** (looks like: `EAABs...xyz`)

⚠️ **IMPORTANT:** Keep this token SECRET! Never share it publicly.

### 1.4 Get Your Instagram Business Account ID

In Graph API Explorer, run this query:

```
GET /me?fields=instagram_business_account
```

From the JSON response, copy the **id** value. It looks like a long number.

### 1.5 Get Your Friend's Instagram User ID

#### Method A: Using Graph API (Recommended)
1. In Graph API Explorer, run:
   ```
   GET /{friend_username}?fields=id
   ```
   (Replace `{friend_username}` with their actual Instagram username, no @ symbol)

2. Copy the **id** from the response

#### Method B: Manual
1. Find your friend's Instagram profile
2. Right-click → Inspect Element
3. Search for `id` in the HTML (more complex)

---

## Step 2: Run Setup Script

Now you have all your credentials. Let's configure N8N:

### Option A: Automated Setup (Recommended)

Open PowerShell in the N8N folder and run:

```powershell
cd "c:\Users\SadokLAADHARI\OneDrive - Timsoft Group\Bureau\N8N"
.\setup_instagram_workflow.ps1
```

The script will:
- Prompt you for credentials
- Create `.env` file
- Create credentials JSON
- Give you next steps

### Option B: Manual Setup

Create a file called `.env` in the N8N folder with:

```
INSTAGRAM_ACCESS_TOKEN=your_long_token_here
INSTAGRAM_BUSINESS_ACCOUNT_ID=123456789
INSTAGRAM_FRIEND_USER_ID=987654321
INSTAGRAM_FRIEND_USERNAME=friend_username
NODE_ENV=production
```

---

## Step 3: Configure N8N Environment Variables

1. Open N8N: **http://localhost:5678**
2. Click the **Menu icon** (☰) → **Settings**
3. Go to **Environment Variables** tab
4. Click **Add Variable** and add these 3 variables:

| Name | Value |
|------|-------|
| `INSTAGRAM_ACCESS_TOKEN` | Your access token |
| `INSTAGRAM_BUSINESS_ACCOUNT_ID` | Your business account ID |
| `INSTAGRAM_FRIEND_USER_ID` | Your friend's user ID |

5. Click **Save**

---

## Step 4: Import the Workflow

### Method 1: Import from File (Easy)

1. In N8N, click **"Workflows"** (left sidebar)
2. Click **"Import from File"**
3. Select: **`Instagram_Advanced_Chat.json`**
4. Click **Import**
5. The workflow will appear in your workflows list

### Method 2: Create Manually

If you prefer to create it manually:

1. Click **"New Workflow"**
2. Click **"+"** to add first node
3. Search and add **"Webhook"** node
4. Add **"HTTP Request"** node:
   - **Method:** POST
   - **URL:** `https://graph.instagram.com/v18.0/{{$env.INSTAGRAM_BUSINESS_ACCOUNT_ID}}/messages`
   - **Headers Tab:**
     - Name: `Authorization`
     - Value: `Bearer {{$env.INSTAGRAM_ACCESS_TOKEN}}`
   - **Body Tab:** (JSON)
     ```json
     {
       "recipient": {
         "id": "{{$env.INSTAGRAM_FRIEND_USER_ID}}"
       },
       "message": {
         "text": "Hello friend! How are you?"
       }
     }
     ```
5. Connect the nodes
6. Click **Save**

---

## Step 5: Test the Workflow

1. Open your imported workflow
2. Click the **"Execute Workflow"** button (play icon)
3. The workflow will:
   - Send a test message to your friend
   - Log the result
   - Show success/error status

4. Check your Instagram:
   - Your friend should receive a message!

---

## 📱 Workflow Features

✅ **Send Messages** - Post messages to your friend  
✅ **Fetch Conversations** - Get chat history  
✅ **Process Chat** - Format and structure messages  
✅ **Log to Sheets** - Save conversations to Google Sheets  
✅ **Error Handling** - Handles API failures gracefully  
✅ **Status Notifications** - Know when messages succeed/fail  

---

## 🔄 Advanced: Schedule Messages

Want messages sent automatically? Modify the trigger:

1. Remove **"Webhook"** node
2. Add **"Schedule"** node
3. Set frequency:
   - **Interval:** Every 1 hour (or custom)
   - **Trigger time:** 9:00 AM, etc.

---

## 🐛 Troubleshooting

### "Access Denied" Error
- ✓ Check token hasn't expired
- ✓ Verify token has correct permissions
- ✓ Generate a new token if unsure

### "Invalid User ID" Error
- ✓ Confirm friend's ID is correct
- ✓ Use Graph API to verify: `GET /{friend_id}?fields=username`
- ✓ Friend needs Instagram Business account

### "Message Not Sent" but No Error
- ✓ Check friend's privacy settings
- ✓ Ensure your app has correct permissions
- ✓ Review N8N execution logs

### Script Won't Run
```powershell
# Fix PowerShell execution policy:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
# Then try again:
.\setup_instagram_workflow.ps1
```

### N8N Not Found
- ✓ Make sure N8N is running: http://localhost:5678
- ✓ Check terminal for errors
- ✓ Restart with: `docker-compose up -d`

---

## 📚 Helpful Resources

| Resource | URL |
|----------|-----|
| Instagram Graph API Docs | https://developers.facebook.com/docs/instagram-api |
| N8N Documentation | https://docs.n8n.io/ |
| Graph API Explorer | https://developers.facebook.com/tools/explorer/ |
| Meta Developers | https://developers.facebook.com/ |

---

## 🎯 Common Use Cases

### 1️⃣ Daily Check-in Message
- Use **"Schedule"** trigger (Daily at 8 AM)
- Send greeting message
- Perfect for staying connected!

### 2️⃣ Conversation Logging
- Use webhook trigger
- Auto-save all conversations to Google Sheets
- Build a chat history

### 3️⃣ Automated Replies
- Add webhook from Instagram
- Process incoming messages
- Send automated response

### 4️⃣ Message with Variables
Change the message text dynamically:
```
Hello {{$json.body.friend_name}}, here's your daily update...
```

---

## ✅ Checklist

Before running, verify:
- [ ] Meta app created
- [ ] Instagram Graph API added
- [ ] Access token generated
- [ ] Business Account ID obtained
- [ ] Friend's User ID obtained
- [ ] N8N running at http://localhost:5678
- [ ] Environment variables set
- [ ] Workflow imported
- [ ] Test execution successful

---

**Ready to go!** Run the setup script or manually configure, then test your workflow. 🎉

Questions? Check the troubleshooting section or review N8N execution logs.
