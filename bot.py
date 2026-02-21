import telebot

bot = telebot.TeleBot('8504322004:AAEF2VbykjK9bJJX68e2H_Ks9pr3N9iX3l8')

@bot.message_handler(commands=['/start'])
def start_message(message):
    bot.send_message(message.chat.id, 'Привет, ты написал мне /start')

bot.polling()