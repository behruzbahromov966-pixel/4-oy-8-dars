from dataclasses import replace

from telebot import TeleBot
from telebot.types import Message, BotCommand

from buttons import main_menu, it_course_buttons, maktab_darslik, ielts


bot= TeleBot("8583845849:AAFRvnGnwMKrX4zlCAnd4Z0cqeorJNI4b-0")
bot.set_my_commands(
    [
        BotCommand("start", "Botni ishga tushirish"),
        BotCommand("help","Yordam uchun")
    ]
)

@bot.message_handler(commands=["start"])
def start(message: Message):
    chat_id=message.chat.id
    user_name=message.from_user.full_name
    bot.send_message(chat_id, f"Assalomu alaykum {user_name}", reply_markup=main_menu())
@bot.message_handler(commands=["help"])
def help(message: Message):
    chat_id=message.chat.id
    bot.send_message(chat_id, "Yordam uchun Adminga murojaat qiling👉 @behruzbek_me")
@bot.message_handler(func=lambda message: message.text == "🌐It courses")
def it(message: Message):
    bot.send_message(message.chat.id,"Kurslar👇", reply_markup=it_course_buttons())
@bot.message_handler(func=lambda message: message.text == "📚Ielts courses")
def ielts_course(message: Message):
    bot.send_message(message.chat.id, "Kurslar👇", reply_markup=ielts())
@bot.message_handler(func=lambda message: message.text == "📚Maktab darsliklari")
def maktab_dars(message: Message):
    chat_id=message.chat.id
    bot.send_message(chat_id, "Sinflarni tanlang👇", reply_markup=maktab_darslik())
@bot.message_handler(func=lambda message: message.text == "1-sinf")
def sinf_1(message: Message):
    chat_id=message.chat.id
    with open("fayllar/1-sinf.docx", "rb") as file:
        bot.send_document(chat_id, file)
    with open("rasmlar/maktab.jpg", "rb") as rasm:
        bot.send_photo(chat_id, rasm)
@bot.message_handler(func=lambda message: message.text == "2-sinf")
def sinf_2(message: Message):
    chat_id=message.chat.id
    with open("fayllar/2-sinf.docx", "rb") as file:
        bot.send_document(chat_id, file)
    with open("rasmlar/maktab.jpg", "rb") as rasm:
        bot.send_photo(chat_id, rasm)
@bot.message_handler(func=lambda message: message.text == "3-sinf")
def sinf_3(message: Message):
    chat_id=message.chat.id
    with open("fayllar/3-sinf.docx", "rb") as file:
        bot.send_document(chat_id, file)
    with open("rasmlar/maktab.jpg", "rb") as rasm:
        bot.send_photo(chat_id, rasm)
@bot.message_handler(func=lambda message: message.text == "4-sinf")
def sinf_4(message: Message):
    chat_id=message.chat.id
    with open("fayllar/4-sinf.docx", "rb") as file:
        bot.send_document(chat_id, file)
    with open("rasmlar/maktab.jpg", "rb") as rasm:
        bot.send_photo(chat_id, rasm)
@bot.message_handler(func=lambda message: message.text == "🔙 Ortga")
def back(message: Message):
    bot.send_message(message.chat.id,"Orqaga", reply_markup=main_menu())
if __name__=="__main__":
    bot.infinity_polling()