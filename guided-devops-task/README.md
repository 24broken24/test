реализовано 2 контейнера:
- backend — Python HTTP-сервер на 8080
- nginx — reverse proxy на 80, проксирует запросы в backend

ответ на GET : Hello from Effective Mobile!
запуск через корневую директорию docker compose up -d --build
проверка работы curl http://localhost
остановка docker compose down