
import os
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters
)

TOKEN = os.environ["BOT_TOKEN"]

FACEBOOK_URL = "https://facebook.com/"
YOUTUBE_URL = "https://youtube.com/"

def main_menu():
    keyboard = [
        [
            InlineKeyboardButton("💬 Auto Reply", callback_data="auto"),
            InlineKeyboardButton("👥 Group Management", callback_data="group")
        ],
        [
            InlineKeyboardButton("📢 Channel Comments", callback_data="channel"),
            InlineKeyboardButton("👋 Welcome Message", callback_data="welcome")
        ],
        [
            InlineKeyboardButton("💰 Wallet Info", callback_data="wallet"),
            InlineKeyboardButton("🎧 Support", callback_data="support")
        ],
        [
            InlineKeyboardButton("📘 Facebook", url=FACEBOOK_URL),
            InlineKeyboardButton("▶️ YouTube", url=YOUTUBE_URL)
        ],
        [
            InlineKeyboardButton("⚙️ Admin Panel", callback_data="admin")
        ]
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "স্বাগতম! 🤖 আমি WalletAgentBot।\n\n"
        "নিচের মেনু থেকে আপনার প্রয়োজনীয় সেবা বেছে নিন।",
        reply_markup=main_menu()
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    messages = {
        "auto": "💬 Auto Reply\nঅটো রিপ্লাই সেটিংস পরবর্তী ধাপে চালু হবে।",
        "group": "👥 Group Management\nগ্রুপ ম্যানেজমেন্ট পরবর্তী ধাপে চালু হবে।",
        "channel": "📢 Channel Comments\nচ্যানেলের কমেন্ট পরিচালনা পরবর্তী ধাপে চালু হবে।",
        "welcome": "👋 Welcome Message\nস্বাগতম বার্তা সেটিংস পরবর্তী ধাপে চালু হবে।",
        "wallet": "💰 Wallet Info\nওয়ালেটের তথ্য এখানে যোগ করা হবে।",
        "support": "🎧 Support\nসাপোর্টের জন্য অ্যাডমিনের সঙ্গে যোগাযোগ করুন।",
        "admin": "⚙️ Admin Panel\nঅ্যাডমিন প্যানেলের কাজ পরবর্তী ধাপে চালু হবে।"
    }

    await query.edit_message_text(
        messages.get(query.data, "সেবা পাওয়া যায়নি।"),
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("⬅️ Main Menu", callback_data="home")]
        ])
    )

async def home(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        "🤖 WalletAgentBot Main Menu",
        reply_markup=main_menu()
    )

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    text = update.message.text.lower()

    if any(word in text for word in ["hello", "hi", "হ্যালো", "হাই"]):
        reply = "হ্যালো! 😊 WalletAgentBot-এ আপনাকে স্বাগতম।"
    elif any(word in text for word in ["thanks", "thank you", "ধন্যবাদ"]):
        reply = "আপনাকেও ধন্যবাদ! ❤️"
    else:
        reply = "আপনার মেসেজ পেয়েছি। আমাদের টিম শীঘ্রই উত্তর দেবে।"

    await update.message.reply_text(reply)

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(home, pattern="^home$"))
    app.add_handler(CallbackQueryHandler(buttons))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply))

    print("WalletAgentBot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
    
