# 🛂 Auth System (Django + JWT + RBAC)

Сервис аутентификации и авторизации на **Django REST Framework** с:
- JWT (access / refresh)
- Role-Based Access Control (RBAC)
- Admin API
- Swagger (OpenAPI)

---

## 🚀 Стек

- Python 3.12
- Django 6.0
- Django REST Framework
- drf-spectacular (Swagger / OpenAPI)
- SQLite (dev)

---

## 📦 Установка

```bash
git clone <repo_url>
cd auth_system
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ Инициализация проекта

Перед началом работы необходимо выполнить миграции и запустить сервер.

### Применение миграций

```bash
python manage.py makemigrations
python manage.py migrate
```
### Запуск

```bash
python manage.py runserver
```

## 👤 Создание пользователей

В проекте используется **кастомная модель User**, поэтому стандартная команда
`createsuperuser` не применяется.

Для быстрого старта реализована management-команда, создающая:
- администратора
- обычного пользователя без прав

### Создание пользователей
Сделано для удобства проверки тестого задания в Swagger http://127.0.0.1:8000/api/docs/#/
```bash
python manage.py seed_users