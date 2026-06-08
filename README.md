# Корпоративный HR-портал

## Описание проекта

Корпоративный HR-портал — это учебный MVP внутреннего веб-портала для сотрудников компании. Система объединяет личный кабинет, корпоративные новости, кадровые заявки, онбординг, адресную книгу, индивидуальный план развития, API и административную панель.

Проект сделан в формате реалистичного внутреннего сервиса: без избыточной enterprise-архитектуры, но с полноценным frontend, backend, базой данных, авторизацией, формами, тестами и подготовкой к deployment.

## Цель работы

Цель проекта — разработать цельное веб-приложение в рамках дисциплины «Языки интернет-программирования» и показать практическое применение тем семестра: HTTP, HTML, CSS, JavaScript, Python, Django, базы данных, клиент-серверное взаимодействие, тестирование и развертывание.

## Реализованный функционал

- Авторизация через Django Authentication.
- Защита внутренних страниц от неавторизованных пользователей.
- Личный кабинет сотрудника.
- Отображение ФИО, должности и отдела.
- Блок «Мотивационная цитата дня» через внешний REST API.
- Корпоративная лента новостей.
- Infinite Scroll новостей через JavaScript и JSON endpoint.
- Раздел КЭДО с кадровыми сервисами.
- Форма заявления на отпуск.
- Backend- и frontend-ограничения дат отпуска.
- Человекочитаемый номер заявки формата `REQ-2026-0001`.
- Даты создания и обновления заявки.
- Сохранение заявок в базе данных.
- Сформированное заявление после отправки формы.
- Онбординг для новых сотрудников.
- Адресная книга сотрудников.
- Поиск сотрудников по имени и отделу.
- Карточка сотрудника.
- Индивидуальный план развития.
- Задачи развития.
- Изменение статуса задач ИПР из таблицы.
- Прогресс выполнения задач ИПР.
- Навыки и связь Many-to-Many между планом развития и навыками.
- Soft delete для доменных сущностей без физического удаления из пользовательских разделов.
- Импорт сотрудников из CSV.
- Swagger/OpenAPI.
- Django Admin.
- Dockerfile и docker-compose.yml.
- Светлая и темная тема.
- Сохранение темы через LocalStorage.
- Unit-тесты.
- Locust-сценарий для нагрузочного тестирования.

## Архитектура

Frontend реализован на Django Templates, HTML, CSS, JavaScript и Bootstrap. Основной интерфейс построен как внутренний корпоративный портал: верхняя навигация, карточки разделов, таблицы, формы и адаптивная верстка.

Backend реализован на Django. Функциональность разделена по приложениям: личный кабинет, сотрудники, новости, КЭДО, онбординг и индивидуальный план развития.

База данных — SQLite. Для учебного MVP этого достаточно: база не требует отдельной настройки, работает локально и подходит для демонстрации моделей, связей и миграций.

API реализован через Django REST Framework. Документация API доступна через drf-spectacular и Swagger UI. JSON endpoint новостей поддерживает параметры `page` и `page_size`, возвращает метаданные пагинации и сохраняет infinite scroll в интерфейсе.

## Используемые технологии

- Python
- Django
- SQLite
- HTML
- CSS
- JavaScript
- Bootstrap
- Django REST Framework
- drf-spectacular
- requests
- Docker
- Nginx
- Gunicorn
- Locust
- coverage.py

## Структура проекта

```text
corporate-hr-portal/
├── accounts/              # личный кабинет, seed demo, внешняя цитата
├── config/                # настройки Django, urls, API serializers/viewsets
├── csv_imports/           # пример CSV-файла для импорта
├── development/           # индивидуальный план развития
├── employees/             # сотрудники, адресная книга, CSV-импорт
├── kedo/                  # кадровые электронные заявки
├── news/                  # корпоративные новости
├── onboarding/            # онбординг
├── static/                # CSS и JavaScript
├── templates/             # Django Templates
├── Dockerfile
├── docker-compose.yml
├── locustfile.py
├── manage.py
├── requirements.txt
└── README.md
```

## ER-диаграмма

```mermaid
erDiagram
    USER ||--o| EMPLOYEE : "profile"
    EMPLOYEE ||--o{ EMPLOYEE : "manager"
    USER ||--o{ NEWS : "author"
    EMPLOYEE ||--o{ LEAVE_REQUEST : "creates"
    EMPLOYEE ||--o{ DEVELOPMENT_PLAN : "has"
    DEVELOPMENT_PLAN ||--o{ DEVELOPMENT_TASK : "contains"
    DEVELOPMENT_PLAN }o--o{ SKILL : "requires"

    EMPLOYEE {
        int id
        string full_name
        string position
        string department
        string email
        string phone
        text bio
        date hire_date
        bool is_deleted
        datetime deleted_at
    }

    NEWS {
        int id
        string title
        text text
        datetime published_at
        string category
        bool is_deleted
        datetime deleted_at
    }

    LEAVE_REQUEST {
        int id
        date start_date
        date end_date
        string vacation_type
        text comment
        string status
        datetime created_at
        datetime updated_at
        bool is_deleted
        datetime deleted_at
    }

    DEVELOPMENT_PLAN {
        int id
        string goal
        text description
        date deadline
        string status
        text manager_comment
        bool is_deleted
        datetime deleted_at
    }

    DEVELOPMENT_TASK {
        int id
        string title
        text description
        string status
        bool is_deleted
        datetime deleted_at
    }

    SKILL {
        int id
        string name
        bool is_deleted
        datetime deleted_at
    }
```

## API новостей

Infinite scroll использует endpoint:

```text
/news/api/feed/?page=1&page_size=6
```

Параметры:

- `page` — номер страницы, некорректные значения приводятся к первой странице;
- `page_size` — размер страницы, по умолчанию `6`, максимум `20`.

Ответ содержит `items`, `current_page`, `total_pages`, `total_items`, `page_size`, `has_next`, `has_previous`, `next_page`, `previous_page`.

## Скриншоты

Раздел подготовлен для скриншотов интерфейса после запуска проекта:

- страница авторизации;
- личный кабинет;
- лента новостей;
- КЭДО;
- адресная книга;
- индивидуальный план развития;
- Swagger UI.

Скриншоты можно сформировать локально после запуска проекта и добавить в каталог `docs/screenshots/`.

## Запуск проекта

1. Клонировать репозиторий:

```bash
git clone https://github.com/hixday28/corporate-hr-portal.git
cd corporate-hr-portal
```

2. Создать виртуальное окружение:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Установить зависимости:

```bash
pip install -r requirements.txt
```

4. Создать `.env`:

```bash
cp .env.example .env
```

5. Заполнить значения в `.env`.

6. Применить миграции:

```bash
python manage.py migrate
```

7. Создать демонстрационные данные:

```bash
python manage.py seed_demo
```

8. Запустить сервер:

```bash
python manage.py runserver
```

Локальный адрес:

```text
http://127.0.0.1:8000
```

## Запуск через Docker

1. Создать `.env`:

```bash
cp .env.example .env
```

2. Заполнить значения в `.env`.

3. Собрать и запустить контейнер:

```bash
docker compose up --build
```

4. Открыть приложение:

```text
http://127.0.0.1:8000
```

Контейнер выполняет миграции, создает демо-данные и запускает приложение через Gunicorn.

## Тестирование

Запуск unit-тестов:

```bash
python manage.py test
```

Проверка покрытия:

```bash
coverage run manage.py test
coverage report
```

Проверка OpenAPI schema:

```bash
python manage.py spectacular --validate --file schema.yml
```

Нагрузочное тестирование:

```bash
locust -f locustfile.py --headless -u 2 -r 2 --run-time 5s --host http://127.0.0.1:8000
```

## Дополнительные возможности

- Dockerfile и docker-compose.yml.
- Production-запуск через Gunicorn.
- Nginx-конфигурация для VPS.
- Swagger/OpenAPI.
- CSV-импорт сотрудников.
- Many-to-Many связь `DevelopmentPlan` ↔ `Skill`.
- Интеграция с внешним REST API.
- Темная тема через LocalStorage.
- Infinite Scroll через JavaScript.
- Расширенная пагинация JSON endpoint новостей.
- Soft delete для сотрудников, новостей, КЭДО-заявок, планов развития, задач и навыков.
- `updated_at` и публичный номер заявки для КЭДО.
- Locust-нагрузочный сценарий.
- Django Admin для управления данными.

## Результаты работы

В результате разработан полноценный учебный веб-проект, который демонстрирует основные темы дисциплины «Языки интернет-программирования». Проект содержит frontend, backend, базу данных, HTTP-взаимодействие, авторизацию, формы, API, тесты и deployment-подготовку. По структуре и функциональности система выглядит как минимально жизнеспособный внутренний HR-портал компании и может быть расширена до более крупного корпоративного сервиса.
