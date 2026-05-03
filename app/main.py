import telebot

import llm_service
from config import CONFIG


bot = telebot.TeleBot(CONFIG.BOT_TOKEN)


@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я бот для работы с Anki")


@bot.message_handler(func=lambda message: True)
def answer(message):
    response = llm_service.ask_agent(message.text)

    bot.reply_to(message, response)

bot.infinity_polling()