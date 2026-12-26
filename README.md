# Веб-Приложение Task Manager
## Это веб приложение для того, чтобы создавать список своих задач и отмечать их выполнение

## В приложении реализованы следующие функции:
- Просмотр списка задач
- Создание новых задач
- Изменение названия существующих задач
- Изменение статуса выполнения
- Удаление задач

### Список технологий, использованных в разработке:

#### Frontend:

- Язык программирования: JavaScript
- Библиотеки: React
- Инструменты для сборки и запуска локального сервера: Vite

#### Backend:

- Язык программирования: Python
- Фреймворки: FastAPI
- Работа с базами данных: SQLAlchemy
- ASGI сервер: uvicorn

#### База данных: 

- PostgreSQL

#### Тестирование: 

- Фреймворки: pytest
- Плагины: pytest-cov

### Структура проекта: 

- task-manager
  - backend
    - api
      - routers
        - __ init __.py
        - tasks.py
      - __ init __.py
      - dependencies.py
    - core
      - config.py
    - db
      - session.py
    - models
      - base.py
      - task.py
    - repositories
      - task.py
    - schemas
      - task.py
    - services
      - task.py
    - tests
      - conftest.py
      - test_api.py
    - venv
    - main.py

  - frontend
    - node_modules
    - src
      - components
        - TaskCard.css
        - TaskCard.jsx
        - Tasks.css
        - Tasks.jsx
      - App.css
      - App.jsx
      - main.jsx
    - .gitignore
    - eslint.config.js
    - index.html
    - package-lock.json
    - package.json
    - vite.config.js
  - README.md


### Запуск приложения:
1. Из корневой папки перейти в 
   ```cd backend ``` 
   и выполнить 
   ``` uvicorn main:app ```

2. Из корневой папки перейти в терминале в 
   ``` cd frontend ```
   и выполнить 
   ``` npm run dev ```

3. Для выполнения тестирования из корневой папки перейти в терминале в
   ``` cd backend ``` 
   и выполнить 
   ``` python -m pytest ```

4. Для выполнения тестирования с покрытием из корневой папки перейти в терминале в
   ``` cd backend ``` 
   и выполнить 
   ``` python -m pytest --cov```

### Планы дальнейшего развития: 
- Добавление описания задачи
- Улучшение внешнего вида приложения
- Добавление новых функций