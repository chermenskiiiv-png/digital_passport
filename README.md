# Цифровой строительный паспорт (Backend)

REST API на Django для хранения данных строительных проектов с ролевым доступом:
- `editor`: создание, просмотр, обновление
- `reader`: только просмотр

## Стек
- Django
- Django REST Framework
- Token Authentication
- SQLite

## Структура данных
Модель `Project`:
- `title` (уникальное название, минимум 3 символа)
- `status` (`draft`, `in_progress`, `completed`)
- `documents` (JSON-список строк)
- `created_at`, `updated_at`

## Быстрый старт
```bash
cd digital_passport
python -m venv .venv
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_roles
python manage.py createsuperuser
python manage.py runserver
```

## Создание пользователей и ролей
После `seed_roles` есть 2 группы: `editor`, `reader`.

Назначение роли пользователю можно сделать через админку (`/admin`) в поле `Groups`.

## Аутентификация
Получение токена:
- `POST /api/auth/token/`
- body (JSON):
```json
{
  "username": "editor",
  "password": "StrongPass123"
}
```
Ответ:
```json
{
  "token": "..."
}
```

Далее добавляйте заголовок:
- `Authorization: Token <ваш_токен>`

## Эндпоинты
- `GET /api/projects/` — список проектов (reader/editor)
- `POST /api/projects/` — создать проект (только editor)
- `GET /api/projects/{id}/` — получить проект (reader/editor)
- `PUT/PATCH /api/projects/{id}/` — обновить проект (только editor)
- `DELETE /api/projects/{id}/` — удалить проект (только editor)

## Валидация
- `title`: минимум 3 символа
- `documents`: только список непустых строк, каждая строка до 500 символов

## Тесты
```bash
python manage.py test
```

Покрыты сценарии:
- reader может читать
- reader не может создавать
- editor может создавать
- невалидные данные отклоняются

## Проверка в Postman
1. Создать 2 пользователя (`editor` и `reader`) и назначить группы через `/admin`.
2. Для каждого получть токен через `POST /api/auth/token/`.
3. Проверка `reader`:
   - `GET /api/projects/` => `200`
   - `POST /api/projects/` => `403`
4. Проверка `editor`:
   - `POST /api/projects/` => `201`
   - `PATCH /api/projects/{id}/` => `200`

## Безопасность
- Все API требуют авторизации по токену.
- Изменение данных ограничено ролью `editor`.
- В production необходимо:
  - выключить `DEBUG`
  - задать безопасный `SECRET_KEY` из переменных окружения
  - ограничить `ALLOWED_HOSTS`
  - использовать HTTPS
