import telebot
import sys
import re
from telebot import types
import google.generativeai as genai

from data import *

user_lang = {}

TOKEN = "8677353068:AAHkQdNicJxIdroxJvCuiHFqetho3Kbld1E"

GEMINI_API_KEY = "AQ.Ab8RN6ImS8xmauVzv00J6LUU7OGh90UyarOoTzQ2Rh26jgoVDA"

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

if len(sys.argv) > 1:
    TOKEN = sys.argv[1]

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    kz = types.KeyboardButton("🇰🇿 Қазақша")
    ru = types.KeyboardButton("🇷🇺 Русский")
    en = types.KeyboardButton("🇬🇧 English")

    markup.add(kz, ru, en)

    bot.send_message(
        message.chat.id,
        "Тілді таңдаңыз / Выберите язык / Choose language",
        reply_markup=markup
    )

def show_menu(chat_id):
    markup = types.ReplyKeyboardMarkup(
        resize_keyboard=True,
        row_width=2
    )

    markup.add(
        "👤 About",
        "🎯 Goal",
        "💻 IT",
        "👨‍🏫 Mentor",
        "📈 Progress",
        "🎮 Hobbies",
        "🏆 Projects",
        "🌐 GitHub"
    )

    bot.send_message(
        chat_id,
        "📋 Menu",
        reply_markup=markup
    )           

@bot.message_handler(func=lambda m: m.text in [
    "🇰🇿 Қазақша",
    "🇷🇺 Русский",
    "🇬🇧 English"
])
def set_language(message):
    
    if message.text == "🇰🇿 Қазақша":
        user_lang[message.chat.id] = "kz"

    elif message.text == "🇷🇺 Русский":
        user_lang[message.chat.id] = "ru"

    elif message.text == "🇬🇧 English":
        user_lang[message.chat.id] = "en"

    show_menu(message.chat.id)

@bot.message_handler(commands=['About'])
def about(message):
    lang = user_lang.get(message.chat.id, "kz")
    bot.send_message(message.chat.id, About[lang])

@bot.message_handler(commands=['Goal'])
def goal(message):
    lang = user_lang.get(message.chat.id, "kz")
    bot.send_message(message.chat.id, Goal[lang])

@bot.message_handler(commands=['IT'])
def it_path(message):
    lang = user_lang.get(message.chat.id, "kz")
    bot.send_message(message.chat.id, IT[lang])

@bot.message_handler(commands=['Mentor'])
def mentor(message):
    lang = user_lang.get(message.chat.id, "kz")
    bot.send_message(message.chat.id, Mentor[lang])

@bot.message_handler(commands=['Progress'])
def progress(message):
    lang = user_lang.get(message.chat.id, "kz")
    bot.send_message(message.chat.id, Progress[lang])

@bot.message_handler(commands=['Hobbies'])
def hobby(message):
    lang = user_lang.get(message.chat.id, "kz")
    bot.send_message(message.chat.id, Hobbies[lang])

@bot.message_handler(commands=['Projects'])
def projects(message):
    lang = user_lang.get(message.chat.id, "kz")
    bot.send_message(message.chat.id, Projects[lang])

@bot.message_handler(commands=['github'])
def github(message):
    markup = types.InlineKeyboardMarkup()

    btn = types.InlineKeyboardButton(
        "🌐 Open GitHub",
        url=GITHUB
    )

    markup.add(btn)

    bot.send_message(
        message.chat.id,
        "Менің GitHub репозиторийім:",
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text in [
    "👤 About",
    "🎯 Goal",
    "💻 IT",
    "👨‍🏫 Mentor",
    "📈 Progress",
    "🎮 Hobbies",
    "🏆 Projects",
    "🌐 GitHub"
])
def menu_buttons(message):

    lang = user_lang.get(message.chat.id, "kz")

    if message.text == "👤 About":
        bot.send_message(message.chat.id, About[lang])

    elif message.text == "🎯 Goal":
        bot.send_message(message.chat.id, Goal[lang])

    elif message.text == "💻 IT":
        bot.send_message(message.chat.id, IT[lang])

    elif message.text == "👨‍🏫 Mentor":
        bot.send_message(message.chat.id, Mentor[lang])

    elif message.text == "📈 Progress":
        bot.send_message(message.chat.id, Progress[lang])

    elif message.text == "🎮 Hobbies":
        bot.send_message(message.chat.id, Hobbies[lang])

    elif message.text == "🏆 Projects":
        bot.send_message(message.chat.id, Projects[lang])

    elif message.text == "🌐 GitHub":
        github(message)

@bot.message_handler(func=lambda m: True)
def ai_chat(message):
    try:
        prompt = f"""
        Сен Алижанның жеке портфолио ассистентісің.

        Алижан:
        - Қазақстаннан , Жаңаөзен қаласынан    
        - Киберқауіпсіздікке қызығады
        - Python біледі
        - Telegram боттар жасайды
        - Финляндия мен Германияда оқығысы келеді
        - 13жаста
        - Туған күні 19ақпан 2013жыл
        - Менің менторым:
CapEducation мұғалімдері, соның ішінде Кобланды тичер.
        - Хобби:
- Домбыра ойнау
- Кітап оқу
- Ағылшын тілі
- IT саласында жаңа нәрселерді үйрену
        - Үздік жұмыстары:

1. Telegram Bot-тар
2. Django сайт
3. Python ойындары

        Сұрақ:
        {message.text}
        """

        response = model.generate_content(prompt)

        bot.reply_to(message, response.text)

    except Exception as e:
    
     bot.reply_to(message, f"Қате: {e}")
print("Бот қосды")

try:
    bot.infinity_polling()
except Exception as e:
    print("Қате:", e)
   