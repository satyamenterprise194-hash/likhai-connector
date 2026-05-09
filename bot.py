from flask import Flask, request
import telebot

TOKEN = "8226174265:AAGf6Od2ewZrUdXWkbD7qVIJ2GnH0ywnwUw"

bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@bot.message_handler(commands=['start'])
def start(message):

    bot.reply_to(message, "Bot Working On Render")

@app.route('/webhook', methods=['POST'])
def webhook():

    json_str = request.get_data().decode('UTF-8')

    update = telebot.types.Update.de_json(json_str)

    bot.process_new_updates([update])

    return 'OK', 200

@app.route('/')
def home():

    return "Bot Running"

if __name__ == "__main__":

    bot.remove_webhook()

    bot.set_webhook(
        url="https://YOUR-APP-NAME.onrender.com/webhook"
    )

    app.run(host="0.0.0.0", port=5000)