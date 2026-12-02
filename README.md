# Taski
Приложение для планирования своих задач.

## Локальный запуск

```sh
cp .env.example .env
docker compose up --build -d
```

Приложение доступно на http://127.0.0.1:9080/. Бэкенд применяет миграции
перед запуском Gunicorn. PostgreSQL хранит данные в именованном томе.

## GitHub Actions

При открытии pull request и обновлении ветки `main` выполняются Ruff,
тесты API с PostgreSQL, тесты фронтенда и его сборка. Чтобы при обновлении
`main` публиковать образы, задайте переменную репозитория
`DOCKERHUB_USERNAME` и секрет `DOCKERHUB_TOKEN`. Для уведомлений о публикации
задайте переменную `TELEGRAM_NOTIFY=true` и секреты `TELEGRAM_TOKEN`,
`TELEGRAM_CHAT_ID`.
