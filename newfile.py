import requests
import time
import jdatetime
from datetime import datetime
import json

# =====================================
# تنظیمات ربات
# =====================================

TOKEN ="1856667275:dJy1vv_zqDKK1g_2Ym0DvdOYzQ5BVHzcXTc"
BASE_URL = f"https://tapi.bale.ai/bot{TOKEN}"

# =====================================
# آیدی مدیریت
# =====================================

ADMIN_ID =1060755942

# =====================================
# متغیرها
# =====================================

offset = 0

user_state = {}
selected_student = {}
delay_state = {}
logged_teacher = {}
selected_level = {}

# =====================================
# کد اساتید
# =====================================

teachers = {
    "2511": "شیخ محمد امین اکبری",
    "1976": "شیخ یوسف درودی",
    "4890": "شیخ عبدالجبار درودی",
    "0085": "شیخ خالد روزافزای",
    "2713": "شیخ مالک روزافزای",
    "5817": "شیخ خالد درودی",
    "1069": "شیخ امید شفیعی‌فر",
    "9150": "شیخ سید محمد شریف خطیبی"
}

# =====================================
# دانش‌آموزان
# =====================================

students = {

    "برادران سطح 1": [
        {"name": "علی احمدی", "phone": "09170000000"},
        {"name": "محمد رضایی", "phone": "09170000000"},
        {"name": "حسین کریمی", "phone": "09170000000"},
        {"name": "امیر حسینی", "phone": "09170000000"},
        {"name": "مهدی صادقی", "phone": "09170000000"},
        {"name": "سجاد محمدی", "phone": "09170000000"},
        {"name": "ابوالفضل جعفری", "phone": "09170000000"},
        {"name": "یاسین رحیمی", "phone": "09170000000"},
        {"name": "رضا محمدپور", "phone": "09170000000"},
        {"name": "حمید نادری", "phone": "09170000000"}
    ],

    "برادران سطح 2": [
        {"name": "علی اکبری", "phone": "09170000000"},
        {"name": "محمد کریمی", "phone": "09170000000"},
        {"name": "حسین نوری", "phone": "09170000000"},
        {"name": "امیر مرادی", "phone": "09170000000"},
        {"name": "مهدی قاسمی", "phone": "09170000000"},
        {"name": "سجاد حسینی", "phone": "09170000000"},
        {"name": "ابوالفضل احمدی", "phone": "09170000000"},
        {"name": "یاسین رضایی", "phone": "09170000000"},
        {"name": "رضا رحیمی", "phone": "09170000000"},
        {"name": "حمید جعفری", "phone": "09170000000"}
    ],

    "برادران سطح 3": [
        {"name": "علی نادری", "phone": "09170000000"},
        {"name": "محمد صادقی", "phone": "09170000000"},
        {"name": "حسین محمدی", "phone": "09170000000"},
        {"name": "امیر احمدی", "phone": "09170000000"},
        {"name": "مهدی کریمی", "phone": "09170000000"},
        {"name": "سجاد رضایی", "phone": "09170000000"},
        {"name": "ابوالفضل حسینی", "phone": "09170000000"},
        {"name": "یاسین قاسمی", "phone": "09170000000"},
        {"name": "رضا نوری", "phone": "09170000000"},
        {"name": "حمید اکبری", "phone": "09170000000"}
    ],

    "برادران سطح 4": [
        {"name": "علی محمدپور", "phone": "09170000000"},
        {"name": "محمد رحیمی", "phone": "09170000000"},
        {"name": "حسین احمدی", "phone": "09170000000"},
        {"name": "امیر کریمی", "phone": "09170000000"},
        {"name": "مهدی رضایی", "phone": "09170000000"},
        {"name": "سجاد نادری", "phone": "09170000000"},
        {"name": "ابوالفضل صادقی", "phone": "09170000000"},
        {"name": "یاسین حسینی", "phone": "09170000000"},
        {"name": "رضا جعفری", "phone": "09170000000"},
        {"name": "حمید قاسمی", "phone": "09170000000"}
    ],

    "خواهران سطح 1": [
        {"name": "فاطمه احمدی", "phone": "09170000000"},
        {"name": "زهرا محمدی", "phone": "09170000000"},
        {"name": "سارا کریمی", "phone": "09170000000"},
        {"name": "مریم حسینی", "phone": "09170000000"},
        {"name": "نرگس رضایی", "phone": "09170000000"},
        {"name": "ریحانه صادقی", "phone": "09170000000"},
        {"name": "زینب جعفری", "phone": "09170000000"},
        {"name": "حنا رحیمی", "phone": "09170000000"},
        {"name": "الناز نوری", "phone": "09170000000"},
        {"name": "رها اکبری", "phone": "09170000000"}
    ],

    "خواهران سطح 2": [
        {"name": "فاطمه کریمی", "phone": "09170000000"},
        {"name": "زهرا رضایی", "phone": "09170000000"},
        {"name": "سارا احمدی", "phone": "09170000000"},
        {"name": "مریم محمدی", "phone": "09170000000"},
        {"name": "نرگس حسینی", "phone": "09170000000"},
        {"name": "ریحانه نادری", "phone": "09170000000"},
        {"name": "زینب صادقی", "phone": "09170000000"},
        {"name": "حنا جعفری", "phone": "09170000000"},
        {"name": "الناز رحیمی", "phone": "09170000000"},
        {"name": "رها قاسمی", "phone": "09170000000"}
    ],

    "خواهران سطح 3": [
        {"name": "فاطمه نوری", "phone": "09170000000"},
        {"name": "زهرا اکبری", "phone": "09170000000"},
        {"name": "سارا رضایی", "phone": "09170000000"},
        {"name": "مریم کریمی", "phone": "09170000000"},
        {"name": "نرگس محمدی", "phone": "09170000000"},
        {"name": "ریحانه حسینی", "phone": "09170000000"},
        {"name": "زینب احمدی", "phone": "09170000000"},
        {"name": "حنا صادقی", "phone": "09170000000"},
        {"name": "الناز جعفری", "phone": "09170000000"},
        {"name": "رها محمدپور", "phone": "09170000000"}
    ],

    "خواهران سطح 4": [
        {"name": "فاطمه رحیمی", "phone": "09170000000"},
        {"name": "زهرا قاسمی", "phone": "09170000000"},
        {"name": "سارا نادری", "phone": "09170000000"},
        {"name": "مریم احمدی", "phone": "09170000000"},
        {"name": "نرگس کریمی", "phone": "09170000000"},
        {"name": "ریحانه رضایی", "phone": "09170000000"},
        {"name": "زینب محمدی", "phone": "09170000000"},
        {"name": "حنا حسینی", "phone": "09170000000"},
        {"name": "الناز صادقی", "phone": "09170000000"},
        {"name": "رها جعفری", "phone": "09170000000"}
    ]
}

# =====================================
# ارسال پیام
# =====================================

def send_message(chat_id, text, reply_markup=None):

    url = f"{BASE_URL}/sendMessage"

    data = {
        "chat_id": chat_id,
        "text": text
    }

    if reply_markup:
        data["reply_markup"] = json.dumps(
            reply_markup,
            ensure_ascii=False
        )

    requests.post(url, data=data)

# =====================================
# تاریخ شمسی + روز فارسی
# =====================================

def get_persian_date():

    today = jdatetime.date.today()

    weekdays = {
        "Saturday": "شنبه",
        "Sunday": "یکشنبه",
        "Monday": "دوشنبه",
        "Tuesday": "سه‌شنبه",
        "Wednesday": "چهارشنبه",
        "Thursday": "پنج‌شنبه",
        "Friday": "جمعه"
    }

    weekday_fa = weekdays.get(
        datetime.today().strftime("%A"),
        "—"
    )

    date_str = f"{today.year}/{today.month:02d}/{today.day:02d}"

    return weekday_fa, date_str

# =====================================
# خوش آمدگویی
# =====================================

def welcome_message():

    weekday_fa, date_str = get_persian_date()

    return f"""🌸 بسم الله الرحمن الرحیم 🌸

👋 استاد گرامی، به سیستم هوشمند حضور و غیاب مکتبخانه کرمستج خوش آمدید

📅 تاریخ امروز:
{weekday_fa} - {date_str} (شمسی)

📌 هدف این سامانه:

• ثبت دقیق حضور و غیبت قرآن‌آموزان
• ثبت میزان تأخیر
• مدیریت آموزشی کلاس‌های قرآن
• نظم‌بخشی به فرآیند تعلیم قرآن کریم

🌱 امید است این سامانه گامی مؤثر در پیشرفت فعالیت‌های قرآنی مکتبخانه کرمستج باشد.

🔐 لطفاً کد مرتبط با استاد مربوطه را وارد نمایید:
"""

# =====================================
# پیام ورود استاد
# =====================================

def teacher_welcome(name):

    return f"""🌹 بسم الله الرحمن الرحیم 🌹

👤 استاد ارجمند:
{name}

✨ ورود شما با موفقیت تأیید گردید.

📖 از زحمات ارزشمند شما در مسیر تعلیم قرآن کریم صمیمانه تقدیر و تشکر می‌گردد.

🌱 خداوند متعال به شما توفیق، اخلاص و برکت عطا فرماید.

⬇️ لطفاً یکی از بخش‌های زیر را انتخاب نمایید:
"""

# =====================================
# منوی اصلی
# =====================================

def main_menu():

    return {
        "keyboard": [

            ["برادران سطح 1", "برادران سطح 2"],
            ["برادران سطح 3", "برادران سطح 4"],

            ["خواهران سطح 1", "خواهران سطح 2"],
            ["خواهران سطح 3", "خواهران سطح 4"],

            ["پنل مدیریت"]

        ],

        "resize_keyboard": True
    }

# =====================================
# منوی دانش‌آموزان
# =====================================

def student_keyboard(level):

    buttons = []

    for student in students[level]:
        buttons.append([student["name"]])

    buttons.append(["⬅️ بازگشت"])

    return {
        "keyboard": buttons,
        "resize_keyboard": True
    }

# =====================================
# منوی وضعیت
# =====================================

def action_keyboard():

    return {
        "keyboard": [
            ["❌ غیبت", "⏰ تأخیر"],
            ["⬅️ بازگشت"]
        ],

        "resize_keyboard": True
    }

# =====================================
# دریافت آپدیت
# =====================================

def get_updates():

    global offset

    url = f"{BASE_URL}/getUpdates"

    response = requests.get(
        url,
        params={
            "offset": offset + 1,
            "timeout": 10
        }
    )

    return response.json().get("result", [])

# =====================================
# اجرای ربات
# =====================================

print("Bot is running...")

while True:

    updates = get_updates()

    for update in updates:

        offset = update["update_id"]

        message = update.get("message")

        if not message:
            continue

        chat_id = message["chat"]["id"]

        text = message.get("text", "")

        # =====================================
        # استارت
        # =====================================

        if text == "/start":

            user_state[chat_id] = "await_code"

            send_message(
                chat_id,
                welcome_message()
            )

            continue

        # =====================================
        # بررسی کد استاد
        # =====================================

        if user_state.get(chat_id) == "await_code":

            if text in teachers:

                teacher_name = teachers[text]

                logged_teacher[chat_id] = teacher_name

                user_state[chat_id] = "logged_in"

                send_message(
                    chat_id,
                    teacher_welcome(teacher_name),
                    main_menu()
                )

            else:

                send_message(
                    chat_id,
                    "❌ کد شما اشتباه است.\n\nلطفاً کد مرتبط را وارد فرمایید."
                )

            continue

        # =====================================
        # انتخاب سطح
        # =====================================

        if text in students:

            selected_level[chat_id] = text

            send_message(
                chat_id,
                f"📚 {text}\n\n👨‍🎓 لطفاً قرآن‌آموز موردنظر را انتخاب نمایید:",
                student_keyboard(text)
            )

            continue

        # =====================================
        # انتخاب دانش‌آموز
        # =====================================

        student_found = False

        for level, names in students.items():

            for student in names:

                if text == student["name"]:

                    selected_student[chat_id] = student

                    student_found = True

                    send_message(
                        chat_id,
                        f"""👤 قرآن‌آموز انتخاب‌شده:

{student["name"]}

📱 شماره تماس:
{student["phone"]}

📚 سطح:
{selected_level.get(chat_id)}

📌 لطفاً وضعیت را مشخص نمایید:""",
                        action_keyboard()
                    )

                    break

            if student_found:
                break

        if student_found:
            continue

        # =====================================
        # ثبت غیبت
        # =====================================

        if text == "❌ غیبت":

            st = selected_student.get(chat_id)

            teacher_name = logged_teacher.get(chat_id)

            level_name = selected_level.get(chat_id)

            weekday_fa, date_str = get_persian_date()

            report = f"""📋 گزارش جدید حضور و غیاب

👤 استاد ثبت‌کننده:
{teacher_name}

👨‍🎓 قرآن‌آموز:
{st["name"]}

📱 شماره تماس:
{st["phone"]}

📚 سطح:
{level_name}

📌 وضعیت:
❌ غیبت

📅 تاریخ:
{weekday_fa} - {date_str}
"""

            send_message(
                chat_id,
                f"""{report}

✅ اطلاعات با موفقیت ثبت شد.
📨 گزارش به مدیریت ارسال گردید."""
            )

            send_message(
                ADMIN_ID,
                report
            )

            continue

        # =====================================
        # شروع ثبت تأخیر
        # =====================================

        if text == "⏰ تأخیر":

            delay_state[chat_id] = selected_student.get(chat_id)

            user_state[chat_id] = "waiting_delay"

            send_message(
                chat_id,
                "⏰ لطفاً تعداد دقیقه تأخیر را وارد نمایید:"
            )

            continue

        # =====================================
        # ثبت تأخیر
        # =====================================

        if user_state.get(chat_id) == "waiting_delay":

            if text.isdigit():

                st = delay_state.get(chat_id)

                teacher_name = logged_teacher.get(chat_id)

                level_name = selected_level.get(chat_id)

                weekday_fa, date_str = get_persian_date()

                report = f"""📋 گزارش جدید حضور و غیاب

👤 استاد ثبت‌کننده:
{teacher_name}

👨‍🎓 قرآن‌آموز:
{st["name"]}

📱 شماره تماس:
{st["phone"]}

📚 سطح:
{level_name}

📌 وضعیت:
⏰ تأخیر

🕒 مقدار تأخیر:
{text} دقیقه

📅 تاریخ:
{weekday_fa} - {date_str}
"""

                send_message(
                    chat_id,
                    f"""{report}

✅ اطلاعات با موفقیت ثبت شد.
📨 گزارش به مدیریت ارسال گردید."""
                )

                send_message(
                    ADMIN_ID,
                    report
                )

                user_state[chat_id] = "logged_in"

                delay_state.pop(chat_id, None)

            else:

                send_message(
                    chat_id,
                    "❌ لطفاً فقط عدد وارد نمایید"
                )

            continue

        # =====================================
        # بازگشت
        # =====================================

        if text == "⬅️ بازگشت":

            send_message(
                chat_id,
                "⬅️ به منوی اصلی بازگشتید",
                main_menu()
            )

            continue

        # =====================================
        # پیام پیش‌فرض
        # =====================================

        send_message(
            chat_id,
            "📌 لطفاً یکی از گزینه‌های موجود را انتخاب نمایید."
        )

    time.sleep(1)