import os
import telebot

# گرفتن توکن از تنظیمات سرور
API_TOKEN = os.getenv('BOT_TOKEN')
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام! ربات همه‌کاره شما آنلاین شد و آماده است.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, "پیام شما دریافت شد! در مراحل بعد قابلیت دانلودر را اضافه می‌کنیم.")

if __name__ == "__main__":
    bot.infinity_polling()
  
