# ChessAI BFF — Инструкции для QA-тестера

## 1. Необходимые инструменты
Перед началом тестирования убедитесь, что установлено:
- Docker Desktop
- Postman или VS Code Thunder Client
- Доступ к репозиторию ChessAI BFF

Код писать или что-то настраивать **не нужно**.

---

## 2. Запуск системы (Docker + Database + Backend)

### Шаг 1 — Перейти в папку проекта
```bash
cd chessai/bff
```

### Шаг 2 — Запустить Docker-сервисы
```bash
docker-compose up --build
```
Команда запускает:
- **bff-backend** (FastAPI сервис)
- **postgres-db** (PostgreSQL база данных)

### Шаг 3 — Проверить работу сервисов
Открыть:
```
http://localhost:8000/docs
```
Если Swagger UI загружается — backend работает.

---

## 3. Эндпоинты для тестирования
Эти эндпоинты **не используют** токены и хеширование паролей.

---

### ✔ Test 1 — Health Check
**GET** `http://localhost:8000/health`

**Ожидаемый ответ:**
```json
{
  "status": "ok"
}
```

---

### ✔ Test 2 — Регистрация нового пользователя
**POST** `http://localhost:8000/auth/register`

**Request Body:**
```json
{
  "username": "testuser",
  "password": "1234"
}
```

**Ожидаемый ответ:**
```json
{
  "message": "user created",
  "user_id": 1
}
```

**Возможная ошибка:**
```json
{ "error": "username already exists" }
```

---

### ✔ Test 3 — Логин
**POST** `http://localhost:8000/auth/login`

**Request Body:**
```json
{
  "username": "testuser",
  "password": "1234"
}
```

**Ожидаемый ответ:**
```json
{
  "message": "login ok",
  "user_id": 1
}
```

**Если пароль неверный:**
```json
{ "error": "invalid credentials" }
```

---

### ✔ Test 4 — Получить профиль (версия без токенов)
**GET** `http://localhost:8000/auth/profile?user_id=1`

**Ожидаемый ответ:**
```json
{
  "user_id": 1,
  "username": "testuser"
}
```

---

## 4. Как сообщать об ошибках
Если тест провален, QA должен собрать:

1. Скриншот запроса + ответа  
2. Логи backend-а (Docker или терминал)  
3. Короткое описание проблемы:

```
Test: Login
Steps: Sent username=testuser, password=1234
Expected: login ok
Received: 500 error
Logs: <paste>
```

---

## 5. Остановка системы
Чтобы выключить Docker-контейнеры:
```bash
docker-compose down
```
