#!/usr/bin/env python3
"""
Setup webhook untuk Telegram bot
Jalankan: python setup_webhook.py <vercel_deployment_url>
Contoh: python setup_webhook.py https://anss.vercel.app
"""
import sys
import requests
from config import BOT_TOKEN

def setup_webhook(vercel_url):
    """Setup Telegram webhook"""
    if not BOT_TOKEN:
        print("ERROR: BOT_TOKEN tidak ditemukan di environment variables")
        sys.exit(1)
    
    webhook_url = f"{vercel_url}/webhook"
    
    print(f"Setting up webhook: {webhook_url}")
    
    try:
        # Set webhook
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/setWebhook"
        
        data = {
            "url": webhook_url,
            "allowed_updates": ["message", "callback_query"],
            "drop_pending_updates": False
        }
        
        response = requests.post(url, json=data)
        result = response.json()
        
        if result.get('ok'):
            print("[SUCCESS] Webhook setup berhasil!")
            print(f"URL: {webhook_url}")
            
            # Get webhook info
            info_url = f"https://api.telegram.org/bot{BOT_TOKEN}/getWebhookInfo"
            info_response = requests.get(info_url)
            info = info_response.json()
            
            if info.get('ok'):
                webhook_info = info.get('result', {})
                print(f"\nWebhook Status:")
                print(f"  URL: {webhook_info.get('url', 'N/A')}")
                print(f"  Pending updates: {webhook_info.get('pending_update_count', 0)}")
                print(f"  Last error: {webhook_info.get('last_error_message', 'None')}")
        else:
            print(f"[ERROR] Webhook setup gagal: {result.get('description')}")
            sys.exit(1)
            
    except Exception as e:
        print(f"[ERROR] Exception: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python setup_webhook.py <vercel_url>")
        print("Example: python setup_webhook.py https://anss.vercel.app")
        sys.exit(1)
    
    vercel_url = sys.argv[1].rstrip('/')
    setup_webhook(vercel_url)
