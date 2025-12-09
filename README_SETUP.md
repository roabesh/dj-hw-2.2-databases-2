# Работа с ORM, часть 2 - Инструкция по запуску

## Выполненные задания

### ✅ Задание 1: Миграции (orm_migrations)
- Изменена связь Student ↔ Teacher с ForeignKey на ManyToMany
- Добавлено поле `teachers` с `related_name='students'`
- Обновлен шаблон для отображения всех учителей
- Добавлен `prefetch_related` для оптимизации запросов
- Настроена админка с `filter_horizontal`

### ✅ Задание 2: Связь многие-ко-многим (m2m-relations)
- Созданы модели: Tag, Scope, обновлена Article
- Настроена связь ManyToMany через промежуточную таблицу Scope
- Добавлена валидация: ровно один основной раздел (is_main)
- Настроен ordering: основной раздел первым, остальные по алфавиту
- Настроена админка с TabularInline и валидацией

---

## Быстрый запуск

### Проект 1: Миграции (orm_migrations)

```bash
# Активировать виртуальное окружение
source .venv/bin/activate

# Перейти в директорию проекта
cd orm_migrations

# Запустить сервер
python manage.py runserver

# Открыть в браузере:
# - Главная страница: http://127.0.0.1:8000/
# - Админка: http://127.0.0.1:8000/admin/
```

### Проект 2: Связь многие-ко-многим (m2m-relations)

```bash
# Активировать виртуальное окружение
source .venv/bin/activate

# Перейти в директорию проекта
cd m2m-relations

# Запустить сервер
python manage.py runserver 8001

# Открыть в браузере:
# - Главная страница: http://127.0.0.1:8001/
# - Админка: http://127.0.0.1:8001/admin/
```

---

## Доступ к админке

Для обоих проектов созданы одинаковые учетные данные:

- **Username:** `admin`
- **Password:** `admin`

---

## Технические детали

### Виртуальное окружение
Создано в корне проекта: `.venv`

### Установленные пакеты
- `django==6.0`
- `psycopg2-binary==2.9.11`
- `pillow==12.0.0`

### Базы данных PostgreSQL
- **Проект 1:** `netology_orm_migrations`
- **Проект 2:** `netology_m2m_relations`

---

## Полная установка с нуля

Если нужно настроить проект заново:

```bash
# 1. Создать виртуальное окружение
python3 -m venv .venv
source .venv/bin/activate

# 2. Установить зависимости для проекта 1
cd orm_migrations
pip install -r requirements.txt

# 3. Создать БД и применить миграции
createdb netology_orm_migrations
python manage.py migrate

# 4. Создать суперпользователя
DJANGO_SUPERUSER_PASSWORD=admin python manage.py createsuperuser --noinput --username admin --email admin@example.com

# 5. Запустить сервер
python manage.py runserver

# ===== Для проекта 2 =====

# 6. Установить зависимости для проекта 2
cd ../m2m-relations
pip install pillow

# 7. Создать БД и применить миграции
createdb netology_m2m_relations
python manage.py migrate

# 8. Загрузить данные
python manage.py loaddata articles.json

# 9. Создать теги и связи (выполнить в shell)
python manage.py shell
# ... выполнить скрипт создания тегов

# 10. Создать суперпользователя
DJANGO_SUPERUSER_PASSWORD=admin python manage.py createsuperuser --noinput --username admin --email admin@example.com

# 11. Запустить сервер
python manage.py runserver 8001
```

---

## Проверка работоспособности

### Проект 1 (Миграции)
- Открыть http://127.0.0.1:8000/
- Должен отображаться список учеников с несколькими учителями
- Каждый ученик имеет 2 учителей
- Пример: "Бабаева Вера Ивановна 8А - Преподаватели: Карякин Владимир Владимирович Математика, Наумкин Анатолий Андреевич Рус яз"

### Проект 2 (M2M Relations)
- Открыть http://127.0.0.1:8001/
- Должны отображаться статьи с тегами
- Основной тег выделен синим цветом (badge-primary)
- Дополнительные теги серого цвета (badge-secondary)
- Основной тег всегда идет первым

### Админка
В админке можно:
- Добавлять/редактировать студентов и учителей (проект 1)
- Добавлять/редактировать статьи и теги (проект 2)
- Для статей валидация не позволит сохранить без основного раздела или с несколькими основными разделами

---

## Оптимизации

### Проект 1
- Использован `prefetch_related('teachers')` для оптимизации запросов к связанным учителям
- В админке использован `filter_horizontal` для удобного выбора учителей

### Проект 2
- Использован `prefetch_related('scopes__tag')` для оптимизации запросов
- Настроен `ordering` в модели Scope для автоматической сортировки
- Добавлена валидация на уровне формы для проверки основного раздела

