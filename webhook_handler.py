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
        
        text = message.get('text', '')
        chat_id = message.get('chat', {}).get('id')
        from_user = message.get('from', {}).get('first_name', 'Unknown')
        
        # Log incoming message
        timestamp = datetime.now().isoformat()
        print(f"[MSG {timestamp}] From {from_user} (Chat: {chat_id}): {text}", file=sys.stderr)
        
        # Echo message back for testing
        if text.lower() == '/start':
            response = send_telegram_message(
                chat_id,
                f"Bot aktif! Chat ID: {chat_id}\nAdmin: {ADMIN_CHAT_ID}\nGroup: {GROUP_CHAT_ID}"
            )
            print(f"[RESPONSE] {response}", file=sys.stderr)
        
        elif text.lower() == '/status':
            response = send_telegram_message(
                chat_id,
                "Bot sedang berjalan di Vercel dengan webhook mode!"
            )
        
        else:
            # Echo message
            response = send_telegram_message(chat_id, f"Anda: {text}")
            
    except Exception as e:
        print(f"[ERROR] Failed to handle message: {e}", file=sys.stderr)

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
