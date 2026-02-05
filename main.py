from telegram.ext import ApplicationBuilder, MessageHandler, filters, CallbackQueryHandler
from handlers.welcome_handler import welcome
from handlers.button_handler import button_handler
from handlers.ads_handler import ads_handler
from config import TOKEN

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))
app.add_handler(CallbackQueryHandler(button_handler))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, ads_handler))

if __name__ == "__main__":
    print("Bot is running...")
    app.run_polling()