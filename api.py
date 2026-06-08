import os
from http.server import BaseHTTPRequestHandler
from main import main
import threading

# Flag to track if bot is running
bot_thread = None
bot_running = False

def run_bot():
    """Run the bot in a separate thread"""
    global bot_running
    bot_running = True
    try:
        main()
    except Exception as e:
        print(f"[❌] Bot error: {e}")
        bot_running = False

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        global bot_thread, bot_running
        
        if self.path == '/':
            # Health check
            status = "running" if bot_running else "stopped"
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(f"Bot status: {status}".encode())
            return
        
        elif self.path == '/start':
            # Start the bot
            if not bot_running and (bot_thread is None or not bot_thread.is_alive()):
                bot_thread = threading.Thread(target=run_bot, daemon=True)
                bot_thread.start()
                self.send_response(200)
                self.send_header('Content-type', 'text/plain')
                self.end_headers()
                self.wfile.write(b"Bot started")
            else:
                self.send_response(200)
                self.send_header('Content-type', 'text/plain')
                self.end_headers()
                self.wfile.write(b"Bot is already running")
            return
        
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b"Not found")

# Auto-start bot on module load
if os.environ.get('DYNO') or os.environ.get('VERCEL'):
    bot_thread = threading.Thread(target=run_bot, daemon=True)
    bot_thread.start()
