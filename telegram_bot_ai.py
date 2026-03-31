import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = "8431152831:AAHNpPThKVHplCg1K5-Gdc2p0iyV6EwcGhk"
OLLAMA_URL = "http://localhost:11434/api/generate"


def ask_ai(prompt):
    r = requests.post(
        OLLAMA_URL,
        json={
            "model": "phi3:mini",
            "prompt": prompt,
            "stream": False
        }
    )
    return r.json().get("response", "No response")


async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("MESSAGE RECEIVED:", update.message.text)  # debug

    reply = ask_ai(update.message.text)

    await update.message.reply_text(reply)


app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

print("Boti Chartulia...")
app.run_polling()

