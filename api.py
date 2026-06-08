from http.server import BaseHTTPRequestHandler
import json
import os
import sys
from webhook_handler import handle_update

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        """Handle Telegram webhook POST requests"""
        try:
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            
            print(f"[WEBHOOK] Received {content_length} bytes", file=sys.stderr)
            
            if not body:
                self.send_response(200)
                self.end_headers()
                return
            
            update = json.loads(body.decode('utf-8'))
            print(f"[WEBHOOK] Update type: {update.get('update_id', 'unknown')}", file=sys.stderr)
            
            # Process the update asynchronously
            try:
                handle_update(update)
            except Exception as proc_error:
                print(f"[WEBHOOK] Handler error: {proc_error}", file=sys.stderr)
            
            # Always send 200 OK to Telegram (important!)
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"ok": True}).encode())
            
        except json.JSONDecodeError as je:
            print(f"[ERROR] JSON decode error: {je}", file=sys.stderr)
            self.send_response(400)
            self.end_headers()
        except Exception as e:
            print(f"[ERROR] Webhook error: {e}", file=sys.stderr)
            import traceback
            traceback.print_exc(file=sys.stderr)
            self.send_response(200)  # Still send 200 to avoid retry
            self.end_headers()
    
    def do_GET(self):
        """Handle health checks and webhook setup"""
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                "status": "running",
                "message": "Telegram webhook is active"
            }).encode())
        
        else:
            self.send_response(404)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                "error": "not found"
            }).encode())
    
    def log_message(self, format, *args):
        """Suppress default logging"""
        pass
