import asyncio
from telegram import Update, Bot
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "SIZNING_YANGI_TOKEN"  # BotFather dan olgan token
GROUPS = [-1002201326005]  # Guruh ID lar
reklama_text = "🚕 Termiz – Toshkent qatnov\n📞 +998…\n🕒 24/7 xizmat"
interval = 600  # sekund
running = False

async def send_ads(app):
    global running
    while running:
        for group in GROUPS:
            try:
                await app.bot.send_message(chat_id=group, text=reklama_text)
            except Exception as e:
                print(f"Xato: {e}")
        await asyncio.sleep(interval)

async def reklama(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global reklama_text
    reklama_text = " ".join(context.args)
    await update.message.reply_text("Reklama matni yangilandi ✅")

async def set_interval(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global interval
    interval = int(context.args[0]) * 60
    await update.message.reply_text(f"Interval yangilandi ✅ ({context.args[0]} minut)")

async def start_reklama(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global running
    if not running:
        running = True
        context.application.create_task(send_ads(context.application))
        await update.message.reply_text("Reklama boshlandi 🚀")
    else:
        await update.message.reply_text("Reklama allaqachon ishlamoqda ✅")

async def stop_reklama(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global running
    running = False
    await update.message.reply_text("Reklama to‘xtatildi ⛔")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("reklama", reklama))
app.add_handler(CommandHandler("interval", set_interval))
app.add_handler(CommandHandler("startreklama", start_reklama))
app.add_handler(CommandHandler("stopreklama", stop_reklama))

app.run_polling()
