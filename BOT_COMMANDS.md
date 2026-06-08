# Anss Bot - Orange Carrier Monitor

Bot ini adalah monitor real-time untuk Orange Carrier yang tracking active calls dan mengirimkan notifikasi ke Telegram group.

## Fitur Utama

### 1. **Real-time Call Monitoring** 
- Monitors active calls di Orange Carrier platform
- Detects incoming calls secara otomatis
- Cek status login secara real-time

### 2. **Auto Notifications ke Telegram Group**
- Kirim notifikasi ke group saat ada active calls
- Include informasi: Nomor tujuan, durasi, status
- Support voice recording notifications

### 3. **Voice Recording Download**
- Download recording dari completed calls
- Convert to audio format
- Forward ke Telegram group

---

## Command Reference

### Admin/Personal Commands

| Command | Fungsi | Contoh |
|---------|--------|--------|
| `/start` | Mulai bot, tampilkan info | `/start` |
| `/status` | Cek status bot dan koneksi | `/status` |
| `/help` | Tampilkan bantuan commands | `/help` |
| `/refresh` | Manual refresh monitoring | `/refresh` |
| `/stop` | Stop bot monitoring | `/stop` |

---

## Setup Environment

Bot memerlukan environment variables berikut:

```bash
BOT_TOKEN=8679142754:AAGOJnzPBw-bWBR0iWzkfre7V5TdNLe76yE
ADMIN_CHAT_ID=7562559526
GROUP_CHAT_ID=-1004059178902
ORANGE_EMAIL=your_email@gmail.com
ORANGE_PASSWORD=your_password
ORANGE_COOKIES=optional_cookies_json
```

---

## How It Works

### Local Mode (Polling)
```bash
python main.py
```
Bot akan polling Orange Carrier website dan monitor calls real-time.

### Production Mode (Webhook - Vercel)
Bot berjalan di serverless environment Vercel:
- Receives updates via webhook: `https://anss.vercel.app/webhook`
- Processes messages asynchronously
- Send responses ke admin dan group

---

## Deployment

Bot sudah deployed di:
- **URL**: https://anss.vercel.app
- **Webhook**: https://anss.vercel.app/webhook
- **Status**: Active

### Webhook Setup
Webhook sudah dikonfigurasi otomatis. Jika perlu di-reset:

```bash
curl "https://api.telegram.org/bot{BOT_TOKEN}/setWebhook?url=https://anss.vercel.app/webhook"
```

---

## Troubleshooting

### Bot tidak respond
1. Check webhook status:
```bash
curl "https://api.telegram.org/bot{BOT_TOKEN}/getWebhookInfo"
```

2. Check logs:
```bash
vercel logs --prod
```

3. Kirim test message ke bot

### Error login
- Pastikan `ORANGE_EMAIL` dan `ORANGE_PASSWORD` benar
- Check cookies jika ada di `ORANGE_COOKIES`
- Cek perubahan layout website Orange Carrier

---

## Development

### Local Testing
```bash
# Copy .env.example ke .env
cp .env.example .env

# Edit .env dengan credentials Anda
# Jalankan bot
python main.py
```

### Testing Webhook
```bash
# Send test message to bot
curl -X POST "https://api.telegram.org/bot{BOT_TOKEN}/sendMessage" \
  -H "Content-Type: application/json" \
  -d '{"chat_id": {ADMIN_CHAT_ID}, "text": "Test"}'

# Check webhook info
curl "https://api.telegram.org/bot{BOT_TOKEN}/getWebhookInfo" | python -m json.tool
```

---

## Bot Architecture

```
┌─────────────────┐
│  Telegram API   │
└────────┬────────┘
         │ Webhook
         ↓
    ┌────────────┐
    │  Vercel    │ (Production)
    │ (api.py)   │
    └────┬───────┘
         │
         ↓
   ┌─────────────────┐
   │webhook_handler  │ ← Process messages
   │(webhook mode)   │
   └────────────────┘

Main Bot (main.py)
┌──────────────────────┐
│ Orange Carrier       │
│ Monitoring           │
├──────────────────────┤
│ - Login with cookies │
│ - Monitor calls      │
│ - Download recording │
│ - Send to group      │
└──────────────────────┘
```

---

## Contact & Support

- **Bot**: @anznokfreee_bot (Telegram)
- **Admin Chat**: {ADMIN_CHAT_ID}
- **Group**: {GROUP_CHAT_ID}

---

Last Updated: 2026-01-06
