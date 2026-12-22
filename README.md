# swapi-api-tests

[![API tests](https://github.com/Svellpy/swapi-api-tests/actions/workflows/tests.yml/badge.svg)](https://github.com/Svellpy/swapi-api-tests/actions/workflows/tests.yml)

[English](#english) | [Русский](#русский)

## English

Small set of automated tests for [SWAPI](https://swapi.info), an open API with Star Wars data.
The focus is on links between resources, response structure and response time.

**Stack:** Python 3.10+, pytest, httpx (sync and async), GitHub Actions

### What is covered

| File | Checks |
|------|--------|
| [test_basic.py](tests/test_basic.py) | the API is available, the response is JSON, invalid ids return 404 |
| [test_people.py](tests/test_people.py) | character names, the set of fields for every character, links to the home planet and films, several characters loaded concurrently |
| [test_performance.py](tests/test_performance.py) | response time under 3 seconds |

16 test cases in total.

### How to run

```bash
git clone https://github.com/Svellpy/swapi-api-tests.git
cd swapi-api-tests
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -v
```

### Project structure

```
├── tests/
│   ├── conftest.py        # API client fixture
│   ├── test_basic.py
│   ├── test_people.py
│   └── test_performance.py
└── utils/
    ├── api_client.py      # sync and async clients
    └── helpers.py         # expected fields and test data
```

### Good to know

- **Response time depends on the network.** The 3 second limit is a simple check that the API is not too slow, not a load test.
- **Links are checked in both directions.** A test opens every film of a character and checks that the film lists this character.

See also my main API testing project: [jsonplaceholder-tests](https://github.com/Svellpy/jsonplaceholder-tests).

---

## Русский

Небольшой набор автотестов для [SWAPI](https://swapi.info), открытого API с данными о «Звёздных войнах».
Основное внимание уделено связям между ресурсами, структуре ответа и времени ответа.

**Стек:** Python 3.10+, pytest, httpx (синхронный и асинхронный), GitHub Actions

### Что проверяется

| Файл | Проверки |
|------|----------|
| [test_basic.py](tests/test_basic.py) | API доступен, ответ приходит в JSON, неверные id возвращают 404 |
| [test_people.py](tests/test_people.py) | имена персонажей, набор полей у каждого персонажа, ссылки на родную планету и фильмы, параллельная загрузка нескольких персонажей |
| [test_performance.py](tests/test_performance.py) | время ответа меньше 3 секунд |

Всего 16 тестовых случаев.

### Как запустить

```bash
git clone https://github.com/Svellpy/swapi-api-tests.git
cd swapi-api-tests
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -v
```

### Структура проекта

```
├── tests/
│   ├── conftest.py        # фикстура с API-клиентом
│   ├── test_basic.py
│   ├── test_people.py
│   └── test_performance.py
└── utils/
    ├── api_client.py      # синхронный и асинхронный клиенты
    └── helpers.py         # ожидаемые поля и тестовые данные
```

### Особенности

- **Время ответа зависит от сети.** Лимит в 3 секунды просто показывает, что API не слишком медленный, это не нагрузочный тест.
- **Связи проверяются в обе стороны.** Тест открывает каждый фильм персонажа и проверяет, что персонаж есть в списке этого фильма.

Мой основной проект по тестированию API: [jsonplaceholder-tests](https://github.com/Svellpy/jsonplaceholder-tests).
