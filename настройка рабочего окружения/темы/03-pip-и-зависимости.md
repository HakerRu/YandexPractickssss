# `pip` и зависимости проекта

**Важность: высокая.** Эти команды нужны для установки библиотек и воспроизводимого запуска проекта.

## Основные команды

```bash
python -m pip install requests
python -m pip install pytest==8.4.0
python -m pip list
python -m pip uninstall requests
```

Использование `python -m pip` надёжнее, чем просто `pip`: команда точно относится к выбранному Python.

## Файл `requirements.txt`

```bash
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
```

## Минимальный порядок на новом компьютере

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

