from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os


TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 Meme Hunter Bot فعال شد!\n\n"
        "ربات آماده شکار میم‌کوین‌هاست."
    )


async def scan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔍 در حال اسکن بازار میم‌کوین‌ها..."
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✅ ربات آنلاین است."
    )


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("scan", scan))
app.add_handler(CommandHandler("status", status))


print("Bot Started")

app.run_polling()
