# ⚡ QUICK START - Run This Now!

## Step 1: Get Your Instagram Credentials (5 minutes)

### Visit: https://developers.facebook.com/

1. **Create/Login to Meta App:**
   - Click "My Apps" → "Create App"
   - App Name: "Instagram Chat"
   - Type: Business

2. **Get Access Token:**
   - Go to Tools → Graph API Explorer
   - Click "Generate Access Token"
   - Accept permissions (instagram_business_manage_messages)
   - COPY THIS TOKEN - Save it somewhere

3. **Get Your Business Account ID:**
   - In Graph API Explorer, run: `GET /me?fields=instagram_business_account`
   - Copy the `id` value

4. **Get Friend's User ID:**
   - In Graph API Explorer, run: `GET /{friend_username}?fields=id`
   - Replace {friend_username} with their actual username
   - Copy the `id` value

You now have 3 pieces of information:
- Access Token
- Business Account ID  
- Friend's User ID

---

## Step 2: Run Setup Script

Open PowerShell in this folder and run:

```powershell
.\setup_instagram_workflow.ps1
```

The script will ask you for those 3 credentials and configure everything.

---

## Step 3: Manual N8N Setup (if script doesn't work)

1. Open: http://localhost:5678
2. Settings → Environment Variables
3. Add these 3 variables:
   - INSTAGRAM_ACCESS_TOKEN = [your token]
   - INSTAGRAM_BUSINESS_ACCOUNT_ID = [your account ID]
   - INSTAGRAM_FRIEND_USER_ID = [friend's ID]
4. Click Save

---

## Step 4: Import Workflow

1. In N8N: Workflows → "Import from File"
2. Select: Instagram_Advanced_Chat.json
3. Click Import

---

## Step 5: Test

1. Open the workflow
2. Click "Execute Workflow" button
3. Check Instagram - message should appear!

---

## 🆘 Problems?

**"I can't get the access token"**
→ Make sure you're logged into Meta and have a Business Account

**"Script won't run"**
→ We already fixed execution policy, try again

**"N8N can't connect"**
→ N8N not running. Run from other terminal:
```
cd c:\Users\SadokLAADHARI\OneDrive - Timsoft Group\Bureau\N8N
docker-compose up -d
```

**"Message didn't send"**
→ Check the N8N execution logs for errors

---

## 📖 Full Guide

For detailed help, see: **SETUP_GUIDE.md**

Good luck! 🚀
