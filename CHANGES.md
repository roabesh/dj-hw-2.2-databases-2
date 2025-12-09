# Список изменений

## Задание 1: orm_migrations

### Измененные файлы:

#### `school/models.py`
- Изменено поле `teacher` на `teachers` в модели `Student`
- Тип изменен с `ForeignKey` на `ManyToManyField`
- Добавлен параметр `related_name='students'`

#### `school/views.py`
- Добавлен запрос к БД с `prefetch_related('teachers')`
- Добавлено упорядочивание по `group`
- Данные передаются в контекст через `object_list`

#### `templates/school/students_list.html`
- Изменен вывод с одного учителя на цикл по всем учителям
- Добавлен вложенный цикл `{% for teacher in student.teachers.all %}`
- Добавлено форматирование с запятыми между учителями

#### `school/admin.py`
- Добавлен `filter_horizontal` для удобного выбора учителей
- Добавлен метод `get_teachers` для отображения в списке
- Добавлен метод `get_students_count` для Teacher

### Новые миграции:
- `0002_remove_student_teacher_student_teachers_and_more.py`

---

## Задание 2: m2m-relations

### Измененные файлы:

#### `articles/models.py`
**Добавлены новые модели:**
- `Tag` - модель для хранения тегов (название)
- `Scope` - промежуточная модель связи с полем `is_main`

**Обновлена модель Article:**
- Добавлено поле `tags = models.ManyToManyField(Tag, through='Scope')`
- Добавлено `ordering = ['-published_at']` в Meta

**Модель Scope:**
- `article` - ForeignKey на Article
- `tag` - ForeignKey на Tag
- `is_main` - BooleanField для обозначения основного раздела
- `ordering = ['-is_main', 'tag__name']` - основной первым, остальные по алфавиту

#### `articles/admin.py`
**Добавлен ScopeInlineFormset:**
- Класс `ScopeInlineFormset(BaseInlineFormSet)` с методом `clean()`
- Валидация: проверка наличия ровно одного основного раздела
- Выброс `ValidationError` при нарушении условий

**Добавлен ScopeInline:**
- Использует `TabularInline`
- Использует `ScopeInlineFormset` для валидации

**Обновлен ArticleAdmin:**
- Добавлен `inlines = [ScopeInline]`
- Добавлен метод `get_tags` для отображения тегов в списке

**Добавлен TagAdmin:**
- Регистрация модели Tag
- Метод `get_articles_count` для подсчета статей

#### `articles/views.py`
- Добавлен запрос с `prefetch_related('scopes__tag')`
- Добавлено упорядочивание по `ordering`
- Данные передаются в контекст через `object_list`

### Новые миграции:
- `0002_tag_alter_article_options_scope_article_tags.py`

### Шаблон (без изменений):
- Шаблон `templates/articles/news.html` уже был подготовлен с использованием:
  - `article.scopes.all`
  - `scope.tag.name`
  - `scope.is_main`

---

## Общие улучшения

### Оптимизация:
- Использование `prefetch_related` для минимизации SQL-запросов
- Правильное использование `related_name` для обратных связей

### Best practices:
- Использование `ordering` в Meta для автоматической сортировки
- Валидация на уровне формы (не на уровне модели)
- Использование `through` для промежуточных таблиц M2M
- Использование inline форм в админке для связанных объектов

### Админка:
- `filter_horizontal` для удобного выбора в M2M связях
- `TabularInline` для редактирования связанных объектов
- Кастомные методы отображения для улучшения UX
- Валидация с понятными сообщениями об ошибках

---

## База данных

### PostgreSQL базы:
- `netology_orm_migrations` - для проекта 1
- `netology_m2m_relations` - для проекта 2

### Данные:
- Проект 1: загружены из `school.json`, связи восстановлены и расширены
- Проект 2: загружены из `articles.json`, добавлены теги и связи

---

## Проверка соответствия заданию

### Задание 1 ✓
- [x] Изменена связь с ForeignKey на ManyToMany
- [x] Поле переименовано с `teacher` на `teachers`
- [x] Добавлен `related_name='students'`
- [x] Обновлен шаблон с циклом по учителям
- [x] Создана и применена миграция
- [x] Добавлен `prefetch_related` для оптимизации
- [x] Данные корректно отображаются

### Задание 2 ✓
- [x] Создана модель Tag (только название)
- [x] Создана модель Scope (промежуточная таблица)
- [x] Добавлено поле `is_main` в Scope
- [x] Настроена связь M2M через `through`
- [x] Настроен ordering (основной первым, остальные по алфавиту)
- [x] Создан inline в админке
- [x] Добавлена валидация (ровно один основной раздел)
- [x] Шаблон работает без изменений
- [x] Теги отображаются с правильными стилями

