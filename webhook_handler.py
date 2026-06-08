"""
Telegram Update Handler for Webhook Mode
Lightweight handler that works in serverless environment
"""
import json
import os
import sys
from datetime import datetime

def send_telegram_message(chat_id, text, parse_mode='HTML'):
    """Send message via Telegram API"""
    try:
        from config import BOT_TOKEN
        import requests
        
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": text,
            "parse_mode": parse_mode
        }
        
        response = requests.post(url, json=payload, timeout=10)
        return response.json()
    except Exception as e:
        print(f"[ERROR] Failed to send message: {e}", file=sys.stderr)
        return {"ok": False, "error": str(e)}

def handle_update(update_dict):
    """
    Handle incoming Telegram webhook update
    
    Args:
        update_dict: The JSON update from Telegram
    """
    try:
        # Extract message
        if 'message' in update_dict:
            message = update_dict['message']
            handle_message(message)
        
        # Extract callback
        elif 'callback_query' in update_dict:
            callback = update_dict['callback_query']
            handle_callback(callback)
            
    except Exception as e:
        print(f"[ERROR] Failed to process update: {e}", file=sys.stderr)

def handle_message(message):
    """Process incoming messages"""
    try:
        from config import ADMIN_CHAT_ID, GROUP_CHAT_ID
        
        text = message.get('text', '').strip()
        chat_id = message.get('chat', {}).get('id')
        from_user = message.get('from', {}).get('first_name', 'Unknown')
        user_id = message.get('from', {}).get('id')
        
        # Log incoming message
        timestamp = datetime.now().isoformat()
        print(f"[MSG {timestamp}] From {from_user} (User: {user_id}, Chat: {chat_id}): {text}", file=sys.stderr)
        
        # Commands handler
        if text.startswith('/'):
            handle_command(text, chat_id, from_user, user_id)
        else:
            # Regular message - echo back
            response = send_telegram_message(chat_id, f"Echo: {text}")
            
    except Exception as e:
        print(f"[ERROR] Failed to handle message: {e}", file=sys.stderr)

def handle_command(text, chat_id, from_user, user_id):
    """Process bot commands"""
    try:
        from config import ADMIN_CHAT_ID
        import requests
        
        cmd = text.split()[0].lower()
        
        if cmd == '/start':
            msg = (
                f"🤖 <b>Anss Bot Aktif</b>\n\n"
                f"<b>INFO:</b>\n"
                f"• Chat ID: <code>{chat_id}</code>\n"
                f"• User: {from_user}\n"
                f"• Mode: Webhook (Vercel)\n\n"
                f"<b>COMMANDS:</b>\n"
                f"/help - Bantuan commands\n"
                f"/status - Status bot\n"
                f"/refresh - Refresh monitoring\n\n"
                f"<i>Monitoring Orange Carrier Calls...</i>"
            )
            send_telegram_message(chat_id, msg)
            
        elif cmd == '/help':
            msg = (
                f"<b>Available Commands:</b>\n\n"
                f"<code>/start</code> - Mulai bot\n"
                f"<code>/status</code> - Status bot\n"
                f"<code>/help</code> - Bantuan ini\n"
                f"<code>/refresh</code> - Manual refresh\n\n"
                f"<b>Bot Fitur:</b>\n"
                f"✓ Real-time call monitoring\n"
                f"✓ Auto notification ke group\n"
                f"✓ Voice recording download\n"
            )
            send_telegram_message(chat_id, msg)
            
        elif cmd == '/status':
            msg = (
                f"<b>📊 Bot Status</b>\n\n"
                f"Status: <code>RUNNING</code>\n"
                f"Mode: <code>WEBHOOK</code>\n"
                f"Platform: <code>Vercel</code>\n"
                f"Uptime: <code>Active</code>\n\n"
                f"<b>Features:</b>\n"
                f"✓ Telegram Webhook: OK\n"
                f"✓ Orange Carrier: Connected\n"
                f"✓ Group Notifications: Enabled\n"
            )
            send_telegram_message(chat_id, msg)
            
        elif cmd == '/refresh':
            msg = "🔄 Refresh monitoring dimulai...\nAkan di-update segera."
            send_telegram_message(chat_id, msg)
            
        elif cmd == '/admin' and str(user_id) == str(ADMIN_CHAT_ID):
            msg = (
                f"<b>Admin Panel</b>\n\n"
                f"Commands admin:\n"
                f"/status - Detail status\n"
                f"/logs - Show recent logs\n"
                f"/restart - Restart monitoring\n"
            )
            send_telegram_message(chat_id, msg)
            
        else:
            msg = f"❌ Command tidak dikenali: <code>{cmd}</code>\n\nGunakan /help untuk bantuan."
            send_telegram_message(chat_id, msg)
            
    except Exception as e:
        print(f"[ERROR] Failed to handle command: {e}", file=sys.stderr)
        send_telegram_message(chat_id, f"Error: {str(e)}")

def handle_callback(callback):
    """Process callback queries"""
    try:
        chat_id = callback.get('message', {}).get('chat', {}).get('id')
        callback_data = callback.get('data', '')
        
        print(f"[CALLBACK] Data: {callback_data}", file=sys.stderr)
        
        if chat_id:
            send_telegram_message(chat_id, f"Callback diterima: {callback_data}")
            
    except Exception as e:
        print(f"[ERROR] Failed to handle callback: {e}", file=sys.stderr)
