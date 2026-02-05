from telegram import Update
from telegram.ext import ContextTypes

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == "countries":
        text = "قروبات المبتعثين في معظم الدول:\n\n"                "سويسرا: https://t.me/KSAtoSwiss\n"                "المانيا: https://t.me/KSAtoGermany\n"                "الصين: https://t.me/KSAtoChina\n"                "كوريا: https://t.me/KSAtoKorea\n"                "اليابان: https://t.me/KSAtoJapan\n"                "استراليا: https://t.me/KSAtoAustralia\n"                "ماليزيا: https://t.me/KSAtomalaysia\n"                "امريكا: https://t.me/KSAtoUSA1\n"                "بريطانيا: https://t.me/KSAtoUK\n"                "كندا: https://t.me/KSAtoCanada\n"                "اسبانيا: https://t.me/KSAtospain\n"                "التخصصات الصحية: https://t.me/KSAtoMedical\n"                "دراسة الطيران: https://t.me/SaudiAV1\n"                "حراج المبتعثين: https://t.me/Studentauctions"
        await query.message.reply_text(text)
    
    elif query.data == "guide":
        text = "الدليل الشامل لمعلومات الأبتعاث:\n"                "١- معلومات البداية: https://twitter.com/ksascholarship_/status/1504569380507885569\n"                "٢- برنامج الابتعاث المناسب: https://twitter.com/ksascholarship_/status/1507155459060518915"
        await query.message.reply_text(text)