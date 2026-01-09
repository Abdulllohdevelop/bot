from telebot import TeleBot
from telebot.types import InlineKeyboardButton,InlineKeyboardMarkup
import random
import os 
import pyautogui
bot = TeleBot("8399461257:AAEfqb8upj2zNDVi_lnGK3srVqPRop1JuAk")
def menu_main():
    keboard = InlineKeyboardMarkup()
    keboard.add(
        InlineKeyboardButton("biz haqimizda",callback_data="about"),
        InlineKeyboardButton("o'yinlar",callback_data="game"),
        InlineKeyboardButton("buzishlik",callback_data="hacking"),
        InlineKeyboardButton("My channel",url="https://pypi.org/project/pyTelegramBotAPI")
    )
    return keboard
def hacking():
    keboard = InlineKeyboardMarkup()
    keboard.add(
        InlineKeyboardButton("komputerni o'chirib qo'yish ",callback_data="turn off"),
        InlineKeyboardButton("screen shot ",callback_data="screen"),
        InlineKeyboardButton(" yoz gapiramiz ",callback_data="voice"),
    



        InlineKeyboardButton("My channel",url="https://pypi.org/project/pyTelegramBotAPI"),
        keboard.add(InlineKeyboardButton("🔙Orqaga ",callback_data="back")) 
    )
    return keboard
def block():
    keboard = InlineKeyboardMarkup()
    keboard.add(InlineKeyboardButton("🔙Orqaga ",callback_data="back")) 
    return keboard

@bot.callback_query_handler(func = lambda call: True)
def callback(call):
    chat_id = call.message.chat.id
    msg_id= call.message.message_id
    if call.data == "about":
        bot.delete_message(chat_id,msg_id)
        bot.send_photo(chat_id,photo=open("./img/abdulloh.jpg","rb"),caption="men abdulloh hozirda python dasturlash o'quvchisiman ")
                
        
       
    elif call.data == "game":
        bot.edit_message_text("chingak chuk o'yini, tanla",chat_id,msg_id,reply_markup=block())


    elif call.data == "hacking":
        bot.edit_message_text(
            "💻Hakerlik bo'limi",
            chat_id,
            msg_id,
            reply_markup=hacking()
        )
    elif call.data in ["tosh","qaychi","qog'oz"]:
        user_choise = call.data
        bot_choise = random.choice(["tosh","qaychi","qog'oz"])
        if user_choise == bot_choise:
            result = "durrang"
        elif(
            (user_choise == "tosh" and bot_choise == "qaychi")
            (user_choise == "qaychi" and bot_choise == "qog'oz")
            (user_choise == "qog'oz" and bot_choise == "tosh")
            ):
            result = "siz yutdingiz"
        else:
            result = "komputer yutdi"
        text = f"""Siz tanladingiz:{user_choise}
        bot tanladi:{bot_choise}
        Natija:{result}"""
        bot.edit_message_text(text,chat_id,msg_id,reply_markup=block())
    elif call.data == "turn_off":
        ochirish = os.system("shutdown /s /t10")
        bot.edit_message_text(ochirish,chat_id,msg_id,parse_mode="Markdown",reply_markup=hacking())
    elif call.data == "screen":
        screen_path = "sc.png"
        pyautogui.screenshot(screen_path)
        with open(screen_path,"rb") as photo:
            bot.send_photo(chat_id,photo,caption="screen qilindi")
            
    if os.path.exists(screen_path):
        os.remove(screen_path)
    elif call.data== "voice":
        bot.send_message(chat_id,"siz yozasiz biz gapiramiz",msg_id,reply_markup=hacking())


    elif call.data == "back":
        bot.send_message(
            chat_id,
            "Quyidagilardan birini tanlang👇",


            reply_markup= menu_main()
        )
print("bot ishlamoqda...")
bot.infinity_polling()