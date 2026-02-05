from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        username = member.username or member.first_name
        chat_title = update.effective_chat.title
        welcome_text = f"""اهلا @{username}
نرحب فيك في قروب {chat_title}
نرجو عدم ارسال الرسائل المزعجة والإعلانات"""
        keyboard = [
            [InlineKeyboardButton("قروبات الدول", callback_data="countries")],
            [InlineKeyboardButton("الدليل الشامل", callback_data="guide")],
            [InlineKeyboardButton("ابحث عن مسارك المناسب", url="https://ksa-scholarship.com/tracks/")],
            [InlineKeyboardButton("مكتب تقديم موثوق", url="https://nagmiit.github.io/tamouhfin/")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(welcome_text, reply_markup=reply_markup)