from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import os

TOKEN = os.environ.get("BOT_TOKEN")

async def save_everything(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.text:
        await update.message.reply_text("🧠 Text saved.")
    if update.message.photo:
        await update.message.reply_text("🖼 Photo saved.")
    if update.message.video:
        await update.message.reply_text("🎥 Video saved.")
    if update.message.document:
        await update.message.reply_text("📁 File saved.")
    if update.message.audio:
        await update.message.reply_text("🔊 Audio saved.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.ALL, save_everything))
app.run_polling()
