
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 Welcome to ClipMaster AI!\n\n"
        "Your personal AI video clipping assistant.\n\n"
        "Available commands:\n"
        "/start - Start the bot\n"
        "/help - Get help\n"
        "/about - About ClipMaster AI\n\n"
        "Video clipping features are coming soon!"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 ClipMaster AI Help\n\n"
        "Send /start to begin.\n"
        "Our goal is to turn long videos into short clips."
    )

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ClipMaster AI is an AI-powered video clipping assistant."
    )

def main():
    if not TOKEN:
        raise RuntimeError(
            "BOT_TOKEN is missing. Check your Codespaces secret."
        )

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("about", about))

    print("ClipMaster AI Telegram bot is starting...")

    app.run_polling()

if __name__ == "__main__":
    main()
