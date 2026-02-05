from telegram import Update
from telegram.ext import ContextTypes
import json
from datetime import datetime, timedelta
from config import MAX_ADS, MUTE_DAYS

try:
    with open("data/user_warnings.json", "r") as f:
        user_warnings = json.load(f)
except:
    user_warnings = {}

try:
    with open("data/muted_users.json", "r") as f:
        muted_users = json.load(f)
except:
    muted_users = {}

async def ads_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.message.from_user.id)
    text = update.message.text.lower()

    if update.message.from_user.id in [update.effective_chat.get_member(update.message.from_user.id).status in ["administrator","creator"]]:
        return

    if "http" in text:
        await update.message.delete()

        warnings = user_warnings.get(user_id, 0) + 1
        user_warnings[user_id] = warnings

        with open("data/user_warnings.json", "w") as f:
            json.dump(user_warnings, f)

        if warnings > MAX_ADS:
            until = datetime.now() + timedelta(days=MUTE_DAYS)
            muted_users[user_id] = until.isoformat()

            await update.effective_chat.restrict_member(
                user_id,
                permissions=None,
                until_date=until
            )
            await update.message.reply_text(
                f"تم تقييدك من إرسال الرسائل لمدة {MUTE_DAYS} يوم بسبب تكرار إرسال الإعلانات."
            )