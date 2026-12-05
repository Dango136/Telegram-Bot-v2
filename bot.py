import telebot
import config
print(config.token)
bot = telebot.TeleBot('9084289298:AAGhBdN4O0mA0QNMQVFll5BhQb1yUhZmlQ0')
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь!")

bot.polling()