from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import edge_tts
import os

TOKEN = "8694479934:AAHpTgjGOR1_Z0x2QseqdwUbiSsC8oaKbMo"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! Main tumhara bot hoon 🤖")

async def voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Use: /voice hello")
        return

    text = " ".join(context.args)

    communicate = edge_tts.Communicate(
        text=text,
        voice="hi-IN-MadhurNeural"
    )

    await communicate.save("voice.mp3")

    with open("voice.mp3", "rb") as audio:
        await update.message.reply_voice(audio)

    os.remove("voice.mp3")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("voice", voice))

print("Bot is running...")
app.run_polling()