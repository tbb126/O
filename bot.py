from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
import json
import os

# ================== CONFIG ==================
BOT_TOKEN = "8245972126:AAFHqwfpV8pQzGFgh4OWqoXVWcIAM51R_e4"
ADMIN_ID = 8368517845  # Your Telegram ID
ADMIN_USERNAME = "@V1P3RF"
USERS_FILE = "users.json"

# ================== LOAD USERS ==================
if os.path.exists(USERS_FILE):
    with open(USERS_FILE, "r") as f:
        users = json.load(f)
else:
    users = []

# ================== HELPERS ==================
def save_users():
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

# ================== STYLISH BUTTONS ==================
def main_keyboard():
    keyboard = [
        ["🚀 Start", "🆘 Help"],
        ["🔗 Refer", "✅ Ok"]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False)

# ================== COMMAND HANDLERS ==================
def start(update: Update, context: CallbackContext):
    user = update.effective_user
    chat_id = update.effective_chat.id

    # Add new user
    if user.id not in users:
        users.append(user.id)
        save_users()
        # Notify admin
        context.bot.send_message(
            ADMIN_ID,
            f"📥 New user started:\n👤 {user.first_name} (@{user.username})\n🆔 {user.id}"
        )

    # Welcome message with keyboard
    welcome_text = f"👋 Hello {user.first_name}!\nChoose an option below:"
    context.bot.send_message(chat_id, welcome_text, reply_markup=main_keyboard())

def message_handler(update: Update, context: CallbackContext):
    user = update.effective_user
    chat_id = update.effective_chat.id
    text = update.message.text.strip()

    # ----------- START BUTTON -----------
    if text in ["🚀 Start", "Start"]:
        image_url = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQmr8wCedCbEN-vEZXu0vs-DKXs7gPpqEE_toGanEMILg&s=10"
        link = f"https://black-brimstone.2host.top/site.php?tg_id={user.id}&username={user.username}&first_name={user.first_name}"
        keyboard = InlineKeyboardMarkup([[InlineKeyboardButton("🌐 Open Site", url=link)]])
        context.bot.send_photo(chat_id, image_url, caption="Click below to open the site:", reply_markup=keyboard)

    # ----------- HELP BUTTON -----------
    elif text in ["🆘 Help", "Help"]:
        help_text = (
            f"🛠 Bot Admin: {ADMIN_USERNAME}\n\n"
            "💡 Available Options:\n"
            "- 🚀 Start\n"
            "- 🆘 Help\n"
            "- 🔗 Refer\n"
            "- ✅ Ok\n\n"
            "⭐ Premium Bot Features Coming Soon!"
        )
        context.bot.send_message(chat_id, help_text)

    # ----------- REFER BUTTON -----------
    elif text in ["🔗 Refer", "Refer"]:
        ref_link = f"https://black-brimstone.2host.top/refer.php?userid={user.id}"
        context.bot.send_message(chat_id, f"🔗 Your referral link:\n{ref_link}")

    # ----------- OK BUTTON -----------
    elif text in ["✅ Ok", "Ok"]:
        context.bot.send_message(chat_id, "✅ You clicked Ok! Keep exploring the bot 😉")

    # ----------- UNKNOWN MESSAGE -----------
    else:
        context.bot.send_message(chat_id, "❌ Unknown command. Please use the buttons below.", reply_markup=main_keyboard())

# ================== MAIN ==================
def main():
    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, message_handler))

    print("🤖 Bot is running...")
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
