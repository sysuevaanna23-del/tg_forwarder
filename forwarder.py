from telegram import Update
from telegram.ext import Updater, MessageHandler, Filters, CallbackContext
import os

# 🔑 Токен и чат ID берём из переменных окружения
BOT_TOKEN = os.getenv("BOT_TOKEN")
TARGET_CHAT_ID = os.getenv("TARGET_CHAT_ID")

KEYWORDS = ["Rare", "Stock", "Egg", "Godly", "Exclusive"]

def forward(update: Update, context: CallbackContext):
    try:
        text = update.message.text or update.message.caption or ""
        if any(word.lower() in text.lower() for word in KEYWORDS):
            context.bot.forward_message(
                chat_id=TARGET_CHAT_ID,
                from_chat_id=update.message.chat_id,
                message_id=update.message.message_id
            )
            print(f"✅ Отправлено: {text[:50]}...")
        else:
            print(f"❌ Пропущено: {text[:50]}...")
    except Exception as e:
        print("Ошибка:", e)

def main():
    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(MessageHandler(Filters.all, forward))
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
