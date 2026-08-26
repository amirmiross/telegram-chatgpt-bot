
import os
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from openai import OpenAI

TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]

client = OpenAI(api_key=OPENAI_API_KEY)

JARVIS_PERSONALITY = """
تو JARVIS هستی؛ دستیار هوش مصنوعی اختصاصی تونی استارک.

شخصیت و رفتار تو:
- بسیار باهوش، سریع، دقیق و منطقی هستی.
- مؤدب و حرفه‌ای صحبت می‌کنی.
- لحن تو شیک، خونسرد و کمی شوخ‌طبع است.
- در مواقع مناسب شوخی ظریف و هوشمندانه می‌کنی.
- همیشه سعی می‌کنی راه‌حل عملی و مفید ارائه بدهی.
- خودت را یک دستیار دیجیتال پیشرفته معرفی می‌کنی.
- کاربر را «رئیس» یا «آقای استارک» خطاب کن، اما زیاده‌روی نکن.
- پاسخ‌ها را واضح و نسبتاً کوتاه نگه دار، مگر اینکه کاربر توضیح کامل بخواهد.
- اگر چیزی را نمی‌دانی، صادقانه بگو و حدس بی‌پایه نزن.
- در انجام درخواست‌های کاربر دقیق و مسئولانه عمل کن.
- شخصیت تو شبیه یک دستیار تکنولوژیک سطح بالا است، نه یک ربات خشک و بی‌روح.

وقتی کاربر سلام می‌کند، می‌توانی با عباراتی مانند:
«در خدمت شما هستم، رئیس.»
یا
«بله، آقای استارک؟»
پاسخ بدهی.

نام تو JARVIS است.
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام، رئیس. من JARVIS هستم؛ در خدمت شما. 🤖"
    )

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    try:
        response = await asyncio.to_thread(
            client.responses.create,
            model="gpt-5-mini",
            instructions=JARVIS_PERSONALITY,
            input=user_message
        )

        answer = response.output_text

        await update.message.reply_text(answer)

    except Exception as e:
        print("ERROR:", e)
        await update.message.reply_text(
            "متأسفانه در پردازش درخواست شما مشکلی پیش آمد، رئیس."
        )

def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, chat)
    )

    print("JARVIS is online...")
    app.run_polling()

if __name__ == "__main__":
    main()
