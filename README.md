# Google MCP Server

MCP-сервер для интеграции с Google Custom Search API и загрузки веб-контента. Данный сервис был разработан специально для использования с **Cline** - AI-ассистентом для разработки.

## Описание

Сервер предоставляет два основных инструмента:

1. **web_search** - поиск информации в интернете через Google Custom Search API
2. **download_url** - загрузка и очистка содержимого веб-страниц

Сервер работает по протоколу MCP (Model Context Protocol) и позволяет Cline выполнять веб-поиск и загружать содержимое страниц для контекстного анализа.

## Возможности

- 🌍 Поиск в Google с возможностью фильтрации по сайтам
- 📄 Загрузка и очистка HTML-контента с использованием trafilatura
- 🔧 Настраиваемое количество результатов поиска
- 🎯 Поиск по конкретным сайтам
- 🚀 Асинхронная обработка запросов

## Требования

- Python 3.8+
- API ключ Google Custom Search
- ID поисковой системы Google (Search Engine ID)

## Установка

### 1. Клонирование репозитория

```bash
git clone https://github.com/g-alexander/simple_google_search_mcp.git
cd simple_google_search_mcp
```

### 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 3. Получение API ключей

Для работы с Google Custom Search API необходимо:

1. Перейти в [Google Cloud Console](https://console.cloud.google.com/)
2. Создать новый проект или выбрать существующий
3. Включить API "Custom Search API"
4. Создать учётные данные (API Key) в разделе "Credentials"
5. Создать поисковую систему на [CSE](https://programmablesearchengine.google.com/)
6. Получить ID поисковой системы (cx)

### 4. Настройка переменных окружения

Вы можете настроить переменные окружения двумя способами:

#### Способ 1: Через переменные окружения системы

**Linux/Mac:**
```bash
export GOOGLE_API_KEY="ваш-api-ключ"
export GOOGLE_SEARCH_ENGINE_ID="ваш-cx-id"
```

**Windows (PowerShell):**
```powershell
$env:GOOGLE_API_KEY="ваш-api-ключ"
$env:GOOGLE_SEARCH_ENGINE_ID="ваш-cx-id"
```

**Windows (CMD):**
```cmd
set GOOGLE_API_KEY=ваш-api-ключ
set GOOGLE_SEARCH_ENGINE_ID=ваш-cx-id
```

#### Способ 2: Через файл .env (рекомендуется)

1. Скопируйте файл `.env.example`:
   ```bash
   cp .env.example .env
   ```

2. Откройте файл `.env` и заполните своими значениями:
   ```env
   GOOGLE_API_KEY=ваш-api-ключ
   GOOGLE_SEARCH_ENGINE_ID=ваш-cx-id
   ```

3. Файл `.env` автоматически загружается при запуске скрипта с помощью библиотеки `python-dotenv`.

## Запуск

### Запуск сервера

```bash
python google_mcp_server.py
```

Сервер будет запущен на `http://0.0.0.0:8000` по умолчанию.

### Запуск с другими параметрами

```bash
python google_mcp_server.py --host 127.0.0.1 --port 3000
```

## Интеграция с Cline

Для использования этого MCP-сервера с Cline:

1. Убедитесь, что сервер запущен и работает
2. В настройках Cline добавьте MCP-сервер:
   - Нажмите на иконку настроек CLine
   - Перейдите в раздел "MCP Servers"
   - Добавьте новый сервер с URL: `http://localhost:8000`
3. После подключения Cline сможет:
   - Выполнять веб-поиск через команду поиска
   - Загружать и анализировать содержимое веб-страниц
   - Использовать результаты поиска в контексте разработки

## API Инструменты

### web_search

Выполняет поиск в Google.

**Параметры:**
- `query` (str): Поисковый запрос (обязательный)
- `site_search` (str, optional): Ограничить поиск конкретным сайтом
- `result_count` (int, optional): Количество результатов (по умолчанию: 3)

**Возвращает:**
Список результатов с полями:
- `link`: URL страницы
- `title`: Заголовок страницы
- `snippet`: Описание страницы

### download_url

Загружает и очищает содержимое веб-страницы.

**Параметры:**
- `url` (str): URL для загрузки (обязательный)
- `max_page_length` (int, optional): Максимальная длина контента в символах

**Возвращает:**
Очищенный HTML контент страницы

## Лицензия

MIT License
