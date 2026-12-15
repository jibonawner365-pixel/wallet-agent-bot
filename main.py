
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.environ["BOT_TOKEN"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "স্বাগতম! Welcome to WalletAgentBot! 😊"
    )

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text.lower()

    if "হ্যালো" in msg or "hello" in msg or "hi" in msg:
        await update.message.reply_text("হ্যালো! Hello! কীভাবে সাহায্য করতে পারি?")
    elif "ধন্যবাদ" in msg or "thank" in msg:
        await update.message.reply_text("আপনাকে স্বাগতম! You're welcome!")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
    app.run_polling()

if __name__ == "__main__":
    main()
  
