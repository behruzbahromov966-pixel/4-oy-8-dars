from telebot.types import ReplyKeyboardMarkup,KeyboardButton

def main_menu():
    markup=ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1=KeyboardButton("📚Maktab darsliklari")
    btn2=KeyboardButton("📚Badiiy adabiyotlar")
    btn3=KeyboardButton("📚Ielts courses")
    btn4=KeyboardButton("🌐It courses")
    markup.add(btn1, btn2, btn3, btn4)
    return markup
def it_course_buttons():
    markup=ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    btn1=KeyboardButton("🐍 Python")
    btn2=KeyboardButton("📑 Django")
    btn3=KeyboardButton("📱 Mobilografiya")
    btn4=KeyboardButton("💫 Dizayn")
    btn5=KeyboardButton("🔙 Ortga")
    markup.add(btn1, btn2, btn3, btn4, btn5)
    return markup
def ielts():
    markup=ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    btn1=KeyboardButton("Beginner")
    btn2=KeyboardButton("Pre-Intermadiate")
    btn3=KeyboardButton("Intermadiate")
    btn4=KeyboardButton("Upper-Intermadiate")
    btn5=KeyboardButton("Advenced")
    btn6=KeyboardButton("Proficiency")
    btn7 = KeyboardButton("🔙 Ortga")
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7)
    return markup
def maktab_darslik():
    markup=ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    btn1=KeyboardButton("1-sinf")
    btn2=KeyboardButton("2-sinf")
    btn3=KeyboardButton("3-sinf")
    btn4=KeyboardButton("4-sinf")
    btn5 = KeyboardButton("🔙 Ortga")
    markup.add(btn1, btn2, btn3, btn4, btn5)
    return markup