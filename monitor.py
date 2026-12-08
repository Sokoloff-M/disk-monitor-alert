import requests
import shutil
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

# Загружаем переменные из файла .env
load_dotenv()

# --- НАСТРОЙКИ (читаются из .env) ---
EMAIL_FROM = os.getenv("EMAIL_FROM")
EMAIL_TO = os.getenv("EMAIL_TO")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
THRESHOLD_PERCENT = float(os.getenv("THRESHOLD_PERCENT", 10))

def send_email_alert(free_percent, total_gb, free_gb):
    msg = MIMEMultipart()
    msg['From'] = EMAIL_FROM
    msg['To'] = EMAIL_TO
    msg['Subject'] = "⚠️ Внимание! Мало места на диске!"
    
    body = f"""
    Внимание! Свободное место на диске критически мало.
    
    Свободно: {free_percent:.1f}%
    Всего: {total_gb} GB
    Свободно: {free_gb} GB
    """
    msg.attach(MIMEText(body, 'plain', 'utf-8'))
    
    try:
        server = smtplib.SMTP_SSL('smtp.mail.ru', 465)
        server.login(EMAIL_FROM, EMAIL_PASSWORD)
        text = msg.as_string()
        server.sendmail(EMAIL_FROM, EMAIL_TO, text)
        server.quit()
        print("Уведомление успешно отправлено на почту!")
    except Exception as e:
        print(f"Ошибка отправки письма: {e}")

# --- НОВАЯ ФУНКЦИЯ ДЛЯ VK ---
def send_vk_message(message_text):
    token = os.getenv("VK_TOKEN")
    user_id = os.getenv("VK_USER_ID")
    group_id = os.getenv("GROUP_ID")
    
    url = "https://api.vk.com/method/messages.send"
    params = {
        "user_id": user_id,
        "message": message_text,
        "access_token": token,
        "v": "5.131",
        "random_id": 0,
        "from_group": group_id
    }
    
    try:
        response = requests.get(url, params=params)
        data = response.json()
        if 'error' in data:
            print(f"Ошибка VK API: {data['error']['error_msg']}")
        else:
            print("Уведомление успешно отправлено в VK (от сообщества)!")
    except Exception as e:
        print(f"Ошибка отправки в VK: {e}")
def check_disk_space():
    total, used, free = shutil.disk_usage("/")
    total_gb = total // (2**30)
    free_gb = free // (2**30)
    free_percent = (free / total) * 100
    
    if free_percent < THRESHOLD_PERCENT:
        print(f"⚠️ Внимание! Свободно всего {free_percent:.1f}%")
        
        alert_text = f"⚠️ Мало места на диске! Свободно: {free_percent:.1f}%"
        
        send_email_alert(free_percent, total_gb, free_gb)
        send_vk_message(alert_text)
    else:
        print(f"Всё в порядке. Свободно: {free_percent:.1f}%")

if __name__ == "__main__":
    check_disk_space()
