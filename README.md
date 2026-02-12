# Креативное портфолио (Django)

Готовый сайт-портфолио для дизайнера/фотографа/скинмейкера/рендермейкера.

## Что внутри
- Главная страница с презентацией.
- Отдельная страница с работами и проектами.
- Добавление и удаление работ прямо с сайта.
- Добавление и удаление проектов прямо с сайта.
- Готовая конфигурация под Render.com.

## Стек
- Django
- HTML + CSS + JS
- SQLite (локально)
- Gunicorn + WhiteNoise (прод)

## Локальный запуск
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Открой `http://127.0.0.1:8000`.

---

## Деплой на Render + GitHub (пошагово)

### 1) Запушь код в GitHub
```bash
git init
git add .
git commit -m "Initial portfolio"
git branch -M main
git remote add origin <YOUR_GITHUB_REPO_URL>
git push -u origin main
```

### 2) Создай сервис на Render
- Открой Render → **New +** → **Blueprint**.
- Выбери репозиторий.
- Render автоматически применит `render.yaml`.

### 3) Проверь переменные окружения
Минимально должны быть:
- `DJANGO_SECRET_KEY` (генерируется автоматически)
- `DEBUG=False`
- `ALLOWED_HOSTS=.onrender.com`
- `CSRF_TRUSTED_ORIGINS=https://*.onrender.com`

### 4) (Рекомендуется) Подключи Postgres
По умолчанию можно стартовать на SQLite, но на Render это непостоянное хранилище.
Для продакшена лучше добавить **PostgreSQL** в Render и связать с веб-сервисом:
- Render создаст `DATABASE_URL` автоматически.
- Приложение уже умеет читать `DATABASE_URL` через `dj-database-url`.

### 5) Деплой
- Нажми **Manual Deploy** (или дождись авто-деплоя из `main`).
- Открой URL вида `https://<service>.onrender.com`.

---

## Админка (опционально)
Если хочешь управлять контентом через Django admin:
```bash
python manage.py createsuperuser
```
и зайди на `/admin/`.

## Важно
- В MVP добавление/удаление доступно без авторизации.
- Файлы, загруженные в `media/` на Render, не постоянны (при рестартах могут исчезать).
  Для постоянного хранения изображений лучше подключить S3/Cloudinary.


## Отдельная инструкция по Render
См. файл `RENDER_SETUP.md` с подробным чеклистом настройки.
