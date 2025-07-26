# Mailing Service на Django

Простой сервис для управления рассылками с пользователями, клиентами, сообщениями и рассылками.

## Установка

1. Клонируйте репозиторий:
git clone https://your-repo-url.git
cd config

2. Создайте виртуальное окружение и активируйте его:
python -m venv venv
source venv/bin/activate # Linux/macOS
venv\Scripts\activate # Windows

3. Установите зависимости:
pip install -r requirements.txt

4. Создайте файл `.env` в корне и заполните переменные окружения (пример в README).

5. Примените миграции:
python manage.py migrate

6. Создайте суперпользователя:
python manage.py createsuperuser


7. Запустите сервер:
python manage.py runserver


## Функциональность

- Регистрация и авторизация пользователей
- CRUD для клиентов, сообщений и рассылок
- Админка для управления всеми моделями

## Стек технологий

- Python 3.10+
- Django 4.2+
- PostgreSQL
- SMTP для отправки писем.






