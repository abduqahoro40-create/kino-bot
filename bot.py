import telebot

TOKEN = "8617427470:AAHdOQGAQzJQTOAsJvDvFqyIYAG5c6tgDXM"
ADMIN_ID = 8485939825

bot = telebot.TeleBot(TOKEN)

movies = {}

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Salom! Kino kodini yuboring.")

@bot.message_handler(commands=['add'])
def add_movie(message):
    if message.from_user.id == ADMIN_ID:
        msg = bot.send_message(message.chat.id, "Kod yozing:")
        bot.register_next_step_handler(msg, get_code)

def get_code(message):
    code = message.text
    msg = bot.send_message(message.chat.id, "Endi video yuboring:")
    bot.register_next_step_handler(msg, save_movie, code)

def save_movie(message, code):
    if message.video:
        movies[code] = message.video.file_id
        bot.send_message(message.chat.id, "Saqlandi!")
    else:
        bot.send_message(message.chat.id, "Video yuboring!")

@bot.message_handler(func=lambda message: True)
def send_movie(message):
    code = message.text
    if code in movies:
        bot.send_video(message.chat.id, movies[code])
    else:
        bot.send_message(message.chat.id, "Topilmadi")

bot.infinity_polling()
