import telebot

import anki_service
import llm_service
from config import CONFIG


bot = telebot.TeleBot(CONFIG.BOT_TOKEN)


@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я бот для работы с Anki")


@bot.message_handler(func=lambda message: True)
def answer(message):
    card_data = llm_service.make_card_topics(message.text)
    title = card_data['title']
    card_topics = card_data['cards']

    for topic in card_topics:
        response = anki_service.upload_card(topic['q'], topic['a'], title)
        if response['error'] != None:
            bot.reply_to(message, f'Произошла ошибка с созданием карты! error: {response['error']}')

    anki_service.sync()

    bot.reply_to(message, f'Создано {len(card_topics)} карточек для колоды {title}')

bot.infinity_polling()