# Task API 1.0.0 — итоговый проект

Учебное REST API для управления задачами. Данные хранятся в памяти процесса. Интерфейс OpenAPI доступен в `/docs`.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q
uvicorn src.main:app --port 8000
```

| Маршрут | Операция |
|---|---|
| `GET /health` | Проверить состояние и имя окружения |
| `GET /todos` | Получить список задач и фильтровать по параметру `category` |
| `POST /todos` | Создать задачу с полем `title` |
| `GET /todos/{id}` | Получить задачу |
| `PATCH /todos/{id}` | Изменить логическое поле `done` |
| `DELETE /todos/{id}` | Удалить задачу |

Версия API хранится в `VERSION`. Переменная `APP_ENV` задаёт имя окружения. Рабочие процессы SourceCraft проверяют API и сохраняют архив сборки.
