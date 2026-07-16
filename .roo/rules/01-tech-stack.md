# 01-core

# Project Technology

Используй следующие ограничения проекта.

- Python >= 3.12
- PostgreSQL 16
- psycopg v3
- HTTP только urllib из стандартной библиотеки
- ORM запрещён
- requests запрещён
- Единственный источник истины — PostgreSQL
- Работа с БД только через SQL
- Изменения схемы только через dbmate migrations
- Окружение .venv что бы перейти в него source .venv/bin/activate