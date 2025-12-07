import telebot
from telebot import types
import os

TOKEN = os.environ.get("AAEwgqzAQRENDRwhfiyc1uJjP10EbE2Jvjw")

bot = telebot.TeleBot(TOKEN)

CHANNEL_ID = -1003271042979
INVITE_LINK = "https://t.me/+QuVbb3EuDnw1ZGI6"

def check_subscription(user_id):
    try:
        member = bot.get_chat_member(CHANNEL_ID, user_id)
        if member.status in ["member", "administrator", "creator"]:
            return True
        else:
            return False
    except:
        return False

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id

    if check_subscription(user_id):
        bot.send_video(user_id, open("video.mp4", "rb"), caption="🎬 تفضل المقطع")
    else:
        text = "🔒 لتستلم الفيديو يرجى الاشتراك بالقناة:\n\n"
        text += f"📌 {INVITE_LINK}\n\n"
        text += "ثم اضغط على زر التحقق 👇"

        btn = types.InlineKeyboardMarkup()
        btn.add(types.InlineKeyboardButton("تحقق من الاشتراك 🔄", callback_data="check"))

        bot.send_message(user_id, text, reply_markup=btn)

@bot.callback_query_handler(func=lambda call: call.data == "check")
def callback_check(call):
    user_id = call.from_user.id

    if check_subscription(user_id):
        bot.edit_message_text("✔️ تم التحقق! هذا هو الفيديو:", user_id, call.message.message_id)
        bot.send_video(user_id, open("video.mp4", "rb"))
    else:
        bot.answer_callback_query(call.id, "❌ ما مكمل اشتراك!", show_alert=True)

bot.polling()
