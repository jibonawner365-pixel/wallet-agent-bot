
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

TOKEN = os.environ["BOT_TOKEN"]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "স্বাগতম! 🤖\n"
        "আমি WalletAgentBot। আপনার মেসেজের উত্তর দিতে প্রস্তুত।"
    )


async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    message = update.message.text.lower()

    if any(word in message for word in ["hello", "hi", "হ্যালো", "হাই"]):
        reply = "হ্যালো! 😊 কীভাবে সাহায্য করতে পারি?"

    elif any(word in message for word in ["thanks", "thank you", "ধন্যবাদ"]):
        reply = "আপনাকেও ধন্যবাদ! ❤️"

    else:
        reply = "আপনার মেসেজ পেয়েছি। আমরা শীঘ্রই উত্তর দেব।"

    await update.message.reply_text(reply)


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply)
    )

    logging.info("WalletAgentBot is starting...")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
