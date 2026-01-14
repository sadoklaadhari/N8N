# Instagram Chat Workflow Setup Guide

## Prerequisites
Before running the workflow, you need to set up Instagram Graph API credentials.

## Step 1: Get Your Instagram Credentials

### 1.1 Create a Meta App
1. Go to https://developers.facebook.com/
2. Click "My Apps" → "Create App"
3. Choose "Business" type
4. Fill in app details

### 1.2 Set Up Instagram Graph API
1. In your app dashboard, add "Instagram Graph API" product
2. Go to Settings → Basic to get your App ID and App Secret
3. Generate an Access Token:
   - Go to Tools → Graph API Explorer
   - Select your app
   - Get a User Access Token with these permissions:
     - `instagram_business_browse_feed`
     - `instagram_business_manage_messages`
     - `pages_manage_messages`

### 1.3 Get Your Instagram Business Account ID
1. In Graph API Explorer, run this query:
   ```
   GET /me?fields=instagram_business_account
   ```
2. Copy the `id` from the response

### 1.4 Get Your Friend's Instagram User ID
1. Search for your friend's Instagram profile on the platform
2. Or use Graph API: `GET /{username}?fields=id`

## Step 2: Set Environment Variables

Create a `.env` file in the N8N folder:

```
INSTAGRAM_ACCESS_TOKEN=your_access_token_here
INSTAGRAM_BUSINESS_ACCOUNT_ID=your_business_account_id_here
INSTAGRAM_FRIEND_USER_ID=your_friends_user_id_here
```

Or set them in N8N:
1. Open N8N Editor
2. Go to Settings → Environment Variables
3. Add the three variables above

## Step 3: Import the Workflow

### Option 1: Import JSON File
1. In N8N, click "Workflows" → "Import from File"
2. Select `Instagram_Advanced_Chat.json`
3. Click Import

### Option 2: Manual Creation
1. Create a new workflow
2. Add "Manual Trigger" node
3. Add "HTTP Request" node:
   - Method: POST
   - URL: `https://graph.instagram.com/v18.0/{{$env.INSTAGRAM_BUSINESS_ACCOUNT_ID}}/messages`
   - Body (JSON):
   ```json
   {
     "recipient": {
       "id": "{{$env.INSTAGRAM_FRIEND_USER_ID}}"
     },
     "message": {
       "text": "Hello friend!"
     }
   }
   ```
   - Headers:
     - Authorization: `Bearer {{$env.INSTAGRAM_ACCESS_TOKEN}}`

## Step 4: Configure the Workflow

Edit these in the workflow nodes:

### Send Message Node
- Change the hardcoded message to your desired text
- Or make it dynamic: `{{$json.body.message}}`

### Optional: Add Scheduling
1. Replace "Manual Trigger" with "Schedule" trigger
2. Set frequency (hourly, daily, etc.)

## Step 5: Test the Workflow

1. Click "Test Workflow" button
2. Check the execution results
3. Verify message appears on Instagram

## Workflow Features

✓ Send messages to your friend
✓ Fetch conversation history
✓ Process and format chat history
✓ Log messages to Google Sheets
✓ Error handling
✓ Success notifications

## Troubleshooting

### "Access Denied" Error
- Verify your access token is valid
- Check token permissions include message management
- Ensure token hasn't expired (refresh if needed)

### "Invalid User ID" Error
- Confirm friend's user ID is correct
- User must have an Instagram Business account to receive API messages

### Message Not Sent
- Check webhook is enabled
- Verify environment variables are set correctly
- Review execution logs for detailed errors

## API Documentation
https://developers.facebook.com/docs/instagram-api/reference/ig-user

## Support
For issues, check N8N logs: http://localhost:5678/executions
