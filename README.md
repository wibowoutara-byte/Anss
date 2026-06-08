## Orange Carrier Telegram Bot - Deployed on Vercel

Monitor Orange Carrier live calls with Telegram notifications deployed on Vercel serverless.

### Quick Start

#### 1. Environment Variables

Set these in your Vercel project settings (**Settings → Environment Variables**):

```
BOT_TOKEN         # Your Telegram bot token (get from @BotFather)
ADMIN_CHAT_ID     # Your Telegram user ID (numeric)
GROUP_CHAT_ID     # Group chat ID to receive notifications (negative number)
ORANGE_EMAIL      # Orange Carrier login email
ORANGE_PASSWORD   # Orange Carrier login password
ORANGE_COOKIES    # (Optional) Cookies JSON for direct login
```

#### 2. Get Your IDs

**Bot Token:**
- Message [@BotFather](https://t.me/botfather) on Telegram
- Use `/newbot` to create a new bot
- Copy the token

**Your Chat ID:**
- Message [@userinfobot](https://t.me/userinfobot)
- You'll get your numeric ID

**Group Chat ID:**
- Add bot to your group
- Run: `curl https://api.telegram.org/bot<BOT_TOKEN>/getUpdates`
- Find the group ID (negative number like `-1001234567890`)

#### 3. Setup Webhook

After deployment to Vercel, setup the webhook:

```bash
# Option 1: Direct curl
curl "https://api.telegram.org/bot<BOT_TOKEN>/setWebhook?url=https://<your-vercel-domain>/webhook"

# Option 2: Python script
python setup_webhook.py https://<your-vercel-domain>

# Option 3: Manual from Vercel
Visit: https://<your-vercel-domain>/setup-webhook in your browser
```

### Deployment

1. **Connect GitHub to Vercel**
2. **Deploy:**
   ```bash
   git push origin main
   ```
3. **Set environment variables in Vercel Settings**
4. **Setup webhook** (see step 3 above)

### API Endpoints

- `GET /` - Health check
- `POST /webhook` - Telegram webhook (auto)
- `GET /setup-webhook` - Manual webhook setup

### Architecture

- **api.py** - Vercel serverless handler for webhook
- **webhook_handler.py** - Processes Telegram updates
- **main.py** - Original bot logic (polling mode for local dev)
- **config.py** - Configuration management (env vars)

### Local Development

For local polling mode:

```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
export BOT_TOKEN="your_token"
export ADMIN_CHAT_ID="your_id"
export GROUP_CHAT_ID="group_id"
export ORANGE_EMAIL="email"
export ORANGE_PASSWORD="password"

# Run locally (polling mode)
python main.py
```

### Troubleshooting

**Bot not responding:**
1. Check environment variables are set correctly
2. Verify webhook setup: `curl "https://api.telegram.org/bot<TOKEN>/getWebhookInfo"`
3. Check logs in Vercel dashboard

**Webhook errors:**
- Remove old webhook: `curl "https://api.telegram.org/bot<TOKEN>/setWebhook?url="`
- Then setup new webhook

**Can't find your IDs:**
- See "Get Your IDs" section above

### License

MIT
