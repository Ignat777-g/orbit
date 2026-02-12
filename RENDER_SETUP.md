# Инструкция: настройка Django-портфолио на Render

Ниже — практический чеклист, чтобы сервис стабильно поднялся на Render.

## 1) Подготовь репозиторий на GitHub

Если проект еще не в GitHub:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin <URL_ТВОЕГО_РЕПО>
git push -u origin main
```

## 2) Создай PostgreSQL в Render (рекомендуется)

> Можно запустить на SQLite, но на Render это непостоянное хранилище.

1. В Render нажми **New +** → **PostgreSQL**.
2. Задай имя базы, регион (лучше тот же, что у web-сервиса).
3. Дождись статуса **Available**.

## 3) Запусти веб-сервис из GitHub

### Вариант A (рекомендуется): Blueprint

1. **New +** → **Blueprint**.
2. Выбери репозиторий.
3. Render прочитает `render.yaml` автоматически.
4. Нажми **Apply**.

### Вариант B: Web Service вручную

1. **New +** → **Web Service**.
2. Выбери репозиторий и ветку `main`.
3. Поставь:
   - **Runtime**: Python
   - **Build Command**: `./build.sh`
   - **Start Command**: `gunicorn config.wsgi:application`

## 4) Обязательные переменные окружения

В разделе **Environment** у веб-сервиса добавь:

- `DJANGO_SECRET_KEY` — длинный случайный ключ.
- `DEBUG` = `False`
- `ALLOWED_HOSTS` = `.onrender.com`
- `CSRF_TRUSTED_ORIGINS` = `https://*.onrender.com`

Если используешь Postgres из Render:

- `DATABASE_URL` — обычно подставляется автоматически через связь сервиса и БД.

Дополнительно (по желанию):

- `SECURE_SSL_REDIRECT` = `True`
- `SECURE_HSTS_SECONDS` = `31536000`

## 5) Первый деплой

1. Нажми **Manual Deploy** → **Deploy latest commit**.
2. Убедись в логах, что прошли шаги из `build.sh`:
   - `pip install -r requirements.txt`
   - `python manage.py collectstatic --no-input`
   - `python manage.py migrate`
3. Открой URL вида `https://<service>.onrender.com`.

## 6) Создание админа

Открой **Shell** в Render для web-сервиса и выполни:

```bash
python manage.py createsuperuser
```

После этого админка будет доступна на `/admin/`.

## 7) Частые проблемы и решения

### 403 CSRF verification failed
Проверь `CSRF_TRUSTED_ORIGINS`, должен быть `https://*.onrender.com`.

### DisallowedHost
Проверь `ALLOWED_HOSTS`, должен включать `.onrender.com`.

### Статика не загружается
Проверь, что в логах build есть успешный `collectstatic`.

### Пропадают загруженные картинки
Это нормально для локальной файловой системы на Render.
Для постоянного хранения подключи S3/Cloudinary.

## 8) Рекомендации по следующему шагу

- Закрыть добавление/удаление работ авторизацией (чтобы не было публичного CRUD).
- Добавить отдельное хранилище для медиа (S3/Cloudinary).
- Подключить домен и включить авто-деплой из ветки `main`.
