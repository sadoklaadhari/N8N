# 📦 Instagram Workflow Setup - Files Index

## ✅ Everything is ready! Here's what was created:

### 📚 Documentation Files

| File | Purpose |
|------|---------|
| **QUICK_START.md** | ⚡ Start here! Quick 5-minute guide |
| **SETUP_GUIDE.md** | 📖 Detailed step-by-step setup instructions |
| **INSTAGRAM_SETUP.md** | 🔐 Instagram credentials and API guide |
| **.env.example** | 📝 Template for environment variables |

### 🤖 Workflow Files

Located in `workflows/` folder:

| File | Description |
|------|-------------|
| **Instagram_Chat_Workflow.json** | Basic workflow template |
| **Instagram_Advanced_Chat.json** | Full-featured workflow (recommended) |

### 🛠️ Setup Script

| File | Purpose |
|------|---------|
| **setup_instagram_workflow.ps1** | Automated setup script for credentials |

---

## 🚀 Quick Start (< 5 minutes)

### 1. Get Credentials from Meta (5 min)
Go to: **https://developers.facebook.com/**

You need to obtain:
- ✅ Instagram Access Token
- ✅ Business Account ID
- ✅ Friend's User ID

👉 **Read: QUICK_START.md** - Has all the steps!

### 2. Run Setup Script
```powershell
cd "c:\Users\SadokLAADHARI\OneDrive - Timsoft Group\Bureau\N8N"
.\setup_instagram_workflow.ps1
```

### 3. Import Workflow in N8N
1. Open: http://localhost:5678
2. Workflows → Import from File
3. Select: `Instagram_Advanced_Chat.json`
4. Click Import

### 4. Test
1. Open the workflow
2. Click "Execute Workflow"
3. Check Instagram - message appears! ✨

---

## 📋 File Reading Order

If you're new to this setup:

1. **Start here:** QUICK_START.md (2 min read)
2. **For help:** SETUP_GUIDE.md (detailed, 5 min read)
3. **Reference:** INSTAGRAM_SETUP.md (technical details)
4. **To understand:** Look at workflow JSON files

---

## 🎯 What This Does

The workflow will:
- ✅ Send messages to your friend on Instagram
- ✅ Fetch conversation history
- ✅ Process and format chat data
- ✅ Log conversations (optional: to Google Sheets)
- ✅ Handle errors gracefully
- ✅ Show success/failure status

---

## 🐛 Troubleshooting

If something doesn't work:

1. **Check N8N is running:**
   ```powershell
   docker-compose ps
   ```
   Should show 3 containers (postgres, redis, n8n)

2. **Check credentials are correct:**
   - N8N Settings → Environment Variables
   - Verify all 3 variables are set

3. **Check workflow execution:**
   - Open the workflow
   - Click on a node to see its output
   - Check error messages in logs

4. **Reset environment:**
   ```powershell
   docker-compose down
   docker-compose up -d
   ```

---

## 📱 Next Steps

After setup works:

### Add Scheduling
Replace manual trigger with Schedule trigger to send messages automatically

### Add Google Sheets Logging
Connect to Google Sheets to log all conversations

### Add Multiple Friends
Duplicate the workflow for different friends

### Create Smart Responses
Add functions to generate dynamic messages

---

## 💡 Pro Tips

- Store your access token securely
- Refresh tokens monthly to avoid expiration
- Test with small messages first
- Check Instagram privacy settings if messages don't arrive
- Review N8N logs if anything fails

---

## ✨ You're All Set!

Everything needed is here. Pick a documentation file and follow along. 

**Most people:** Read QUICK_START.md first 👈

Questions? Check SETUP_GUIDE.md for detailed troubleshooting.

Happy automating! 🎉
