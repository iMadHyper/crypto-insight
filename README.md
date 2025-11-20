# 🚀 Crypto Insight

Crypto Insight — это асинхронный сервис для сбора, хранения и предоставления данных о криптовалютах.

Проект включает:
* Backend (FastAPI, Celery, SQLAlchemy, Alembic, PostgreSQL)
* Frontend (React + Typescript + Chart.js)
* Data collectors (Celery + Redis)
* Docker-based окружение с несколькими сервисами
* ORM-модели, схемы валидации (Pydantic), репозитории для работы с БД и сервисный слой

Система собирает данные с CoinGecko API, сохраняет в PostgreSQL и предоставляет REST API для фронтенда и внешних клиентов.

## 📂 Стек технологий

### Backend
* Python 3.12
* FastAPI
* SQLAlchemy (async)
* Alembic (миграции)
* Pydantic (валидация)
* Celery + Redis
* Docker & Docker Compose
* PostgreSQL

### Frontend
* React
* TypeScript
* Axios
* Chart.js


## 🧠 Архитектура проекта
* Celery workers собирают данные по разным расписаниям:
    * crypto_info — раз в неделю
    * historical_chart — раз в сутки
    * market_data — каждые 10 минут
* ORM + репозитории обеспечивают доступ к БД
* Сервисный слой отвечает за бизнес-логику
* Pydantic-схемы выполняют валидацию всех входящих данных
* FastAPI предоставляет REST API
* React фронтенд запрашивает данные и строит графики

## Основные эндпоинты:

* GET /cryptos — список криптовалют
* GET /cryptos/markets — список валют с market data
* GET /cryptos/{crypto_id} — информация по одной валюте
* GET /cryptos/{crypto_id}/markets — crypto market data
* GET /cryptos/{crypto_id}/historical_chart — crypto historical chart data

## 🐳 Запуск проекта (Docker Compose)
```bash
docker compose up --build
```

### Сервисы:
* backend
* celery worker fast
* celery worker slow
* celery beat
* redis
* postgres

### После запуска:

* Backend: http://localhost:8000
* Swagger docs: http://localhost:8000/docs