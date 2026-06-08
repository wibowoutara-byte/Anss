from http.server import BaseHTTPRequestHandler
import json
import os
import sys
from config import BOT_TOKEN, ADMIN_CHAT_ID
from webhook_handler import handle_update

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        """Handle Telegram webhook POST requests"""
        try:
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            
            if not body:
                self.send_response(200)
                self.end_headers()
                return
            
            update = json.loads(body.decode('utf-8'))
            
            # Process the update
            handle_update(update)
            
            # Send 200 OK to Telegram
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"ok": True}).encode())
            
        except json.JSONDecodeError:
            self.send_response(400)
            self.end_headers()
        except Exception as e:
            print(f"[ERROR] Webhook error: {e}", file=sys.stderr)
            self.send_response(500)
            self.end_headers()
    
    def do_GET(self):
        """Handle health checks and webhook setup"""
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                "status": "running",
                "bot_token": "***" if BOT_TOKEN else "not_set"
            }).encode())
        
        elif self.path == '/setup-webhook':
            # Setup webhook URL
            try:
                import requests
                
                # Get current deployment URL
                vercel_url = os.environ.get('VERCEL_URL', 'localhost')
                webhook_url = f"https://{vercel_url}/webhook"
                
                # Set Telegram webhook
                url = f"https://api.telegram.org/bot{BOT_TOKEN}/setWebhook"
                response = requests.post(url, json={"url": webhook_url})
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({
                    "status": "success",
                    "webhook_url": webhook_url,
                    "telegram_response": response.json()
                }).encode())
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({
                    "status": "error",
                    "error": str(e)
                }).encode())
        
        else:
            self.send_response(404)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                "error": "not found",
                "available_endpoints": ["/", "/setup-webhook"]
            }).encode())
    
    def log_message(self, format, *args):
        """Custom logging"""
        print(f"[API] {format % args}", file=sys.stderr)
