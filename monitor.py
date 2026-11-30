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

def check_disk_space():
    total, used, free = shutil.disk_usage("/")
    total_gb = total // (2**30)
    free_gb = free // (2**30)
    free_percent = (free / total) * 100
    
    if free_percent < THRESHOLD_PERCENT:
        print(f"⚠️ Внимание! Свободно всего {free_percent:.1f}%")
        send_email_alert(free_percent, total_gb, free_gb)
    else:
        print(f"Всё в порядке. Свободно: {free_percent:.1f}%")

if __name__ == "__main__":
    check_disk_space()
