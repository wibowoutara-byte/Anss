"""
Telegram Update Handler
Processes incoming Telegram webhook updates and distributes to handlers
"""
import json
from telebot import types

def handle_update(update_dict):
    """
    Handle incoming Telegram webhook update
    
    Args:
        update_dict: The JSON update from Telegram
    """
    try:
        update = types.Update.de_json(update_dict)
        
        if update.message:
            handle_message(update.message)
        elif update.callback_query:
            handle_callback(update.callback_query)
    except Exception as e:
        print(f"[ERROR] Failed to process update: {e}")

def handle_message(message):
    """Process incoming messages"""
    try:
        text = message.text or ""
        chat_id = message.chat.id
        
        # Log the message
        print(f"[MSG] Chat {chat_id}: {text}")
        
        # Import bot here to avoid circular imports
        from main import bot, process_message
        
        # Send to main bot handler
        if hasattr(bot, 'process_message'):
            bot.process_message(message)
        elif callable(process_message):
            process_message(message)
            
    except Exception as e:
        print(f"[ERROR] Failed to handle message: {e}")

def handle_callback(callback_query):
    """Process callback queries"""
    try:
        from main import bot
        
        if hasattr(bot, 'process_callback'):
            bot.process_callback(callback_query)
    except Exception as e:
        print(f"[ERROR] Failed to handle callback: {e}")
