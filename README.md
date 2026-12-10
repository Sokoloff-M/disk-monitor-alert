# Disk Monitor & Alert

Скрипт для мониторинга свободного места на диске с отправкой уведомлений на Email при достижении критического порога.

## 🛠️ Стек технологий
*   Python 3
*   `smtplib` (отправка email)
*   `python-dotenv` (работа с переменными окружения)
*   VK API (Bots/Community)
*   ## 🐳 Запуск через Docker
1. Соберите образ:
   ```bash
   docker build -t disk-monitor .
2. Запустите контейнер
3. docker run --rm --env-file .env disk-monitor

## 🚀 Как использовать
1. Установите зависимости:
   ```bash
   pip install python-dotenv
