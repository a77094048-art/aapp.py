import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from flask import Flask
import threading
import os

# التوكن الخاص بك
TOKEN = "8788057411:AAFt0eEO19-QVKSchKaIky9raKY11QnVEyQ"
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is Running Live!"

@bot.message_handler(commands=['start'])
def start(message):
    text = "🔥 اختر التطبيق اللي بدك:\n\n📱 سوشيال | 🎮 ألعاب | 🎬 ترفيه"
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(
        InlineKeyboardButton("📘 Facebook", callback_data="Facebook"),
        InlineKeyboardButton("📸 Instagram", callback_data="Instagram"),
        InlineKeyboardButton("🎵 TikTok", callback_data="TikTok"),
        InlineKeyboardButton("💬 Telegram", callback_data="Telegram"),
        InlineKeyboardButton("🟢 WhatsApp", callback_data="WhatsApp"),
        InlineKeyboardButton("👻 Snapchat", callback_data="Snapchat"),
        InlineKeyboardButton("▶️ YouTube", callback_data="YouTube"),
        InlineKeyboardButton("🎬 Netflix", callback_data="Netflix"),
        InlineKeyboardButton("🎧 Spotify", callback_data="Spotify"),
        InlineKeyboardButton("🎮 PUBG", callback_data="PUBG"),
        InlineKeyboardButton("🎯 Call of Duty", callback_data="COD"),
        InlineKeyboardButton("🔥 Free Fire", callback_data="FreeFire"),
        InlineKeyboardButton("🌐 Google", callback_data="Google"),
        InlineKeyboardButton("📧 Gmail", callback_data="Gmail"),
        InlineKeyboardButton("🗺️ Maps", callback_data="Maps"),
        InlineKeyboardButton("🛒 Amazon", callback_data="Amazon"),
        InlineKeyboardButton("🛍️ AliExpress", callback_data="AliExpress"),
        InlineKeyboardButton("🎮 Discord", callback_data="Discord"),
        InlineKeyboardButton("📹 Zoom", callback_data="Zoom")
    )
    bot.send_message(message.chat.id, text, reply_markup=markup)

links = {
    "Facebook": "https://www.facebook.com",
    "Instagram": "https://www.instagram.com",
    "TikTok": "https://www.tiktok.com",
    "Telegram": "https://t.me",
    "WhatsApp": "https://www.whatsapp.com",
    "Snapchat": "https://www.snapchat.com",
    "YouTube": "https://www.youtube.com",
    "Netflix": "https://www.netflix.com",
    "Spotify": "https://www.spotify.com",
    "PUBG": "https://pubg.com",
    "COD": "https://www.callofduty.com",
    "FreeFire": "https://ff.garena.com",
    "Google": "https://www.google.com",
    "Gmail": "https://mail.google.com",
    "Maps": "https://maps.google.com",
    "Amazon": "https://www.amazon.com",
    "AliExpress": "https://www.aliexpress.com",
    "Discord": "https://discord.com",
    "Zoom": "https://zoom.us"
}

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    bot.answer_callback_query(call.id)
    if call.data in links:
        bot.send_message(call.message.chat.id, f"🔗 رابط التطبيق:\n{links[call.data]}")
    else:
        bot.send_message(call.message.chat.id, f"اخترت: {call.data}")

def run_flask():
    app.run(host="0.0.0.0", port=10000)

if __name__ == "__main__":
    # تشغيل Flask في خيط منفصل
    threading.Thread(target=run_flask).start()
    # تشغيل البوت
    bot.infinity_polling()
