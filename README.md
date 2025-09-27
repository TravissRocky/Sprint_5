# Проект: UI-автотесты для учебного сервиса

Этот проект содержит простые UI-автотесты на Selenium для учебного сервиса [`qa-desk`](https://qa-desk.stand.praktikum-services.ru/).

## Сценарии, покрытые тестами
- Регистрация пользователя (валидный кейс)
- Регистрация с email не по маске
- Регистрация уже существующего пользователя
- Login пользователя
- Logout пользователя
- Создание объявления неавторизованным пользователем
- Создание объявления авторизованным пользователем

## Требования
- Python 3.9+
- Google Chrome установлен локально
- Selenium 4 (Selenium Manager автоматически подберёт драйвер Chrome)

## Установка
```bash
pip install -r requirements.txt
```

## Настройка
Перед запуском тестов откройте файл `config.py` и укажите корректные данные:
- `TEST_USER_EMAIL` и `TEST_USER_PASSWORD` — заранее созданный тестовый пользователь для Login/Logout/Создания объявления.

Локаторы находятся в модуле `locators/`

## Запуск
Запустить все тесты:
```bash
pytest -v
```

Запустить тесты одного модуля:
```bash
pytest -v tests/test_registration.py
```

## Структура проекта
```
.
├── config.py
├── locators/
│   ├── __init__.py
│   ├── auth.py
│   ├── common.py
│   ├── ads.py
│   └── profile.py
├── tests/
│   ├── conftest.py
│   ├── test_registration.py
│   ├── test_login.py
│   ├── test_logout.py
│   └── test_ads.py
├── utils/
│   ├── __init__.py
│   └── generators.py
├── requirements.txt
└── README.md
```