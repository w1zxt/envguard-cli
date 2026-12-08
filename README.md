# envguard-cli

CLI для безопасной сверки .env с .env.example. Утилита сравнивает только имена переменных и никогда не выводит их значения.

## Что проверяет
- Переменные, которые есть в .env.example, но отсутствуют в .env.
- Переменные, которые есть в .env, но не описаны в .env.example.
- Поддерживает комментарии и префикс export.
- Обычный и JSON-вывод; код завершения для CI через --strict.

## Использование
Требуется Python 3.10+.

~~~bash
python envguard.py
python envguard.py --env .env.production --example .env.example --strict
python envguard.py --json
~~~

Пример вывода содержит только имена ключей, не значения. По умолчанию утилита ищет .env и .env.example в текущей директории.

## Тесты
~~~bash
python -m unittest discover -s tests
~~~

Не добавляй реальные .env-файлы в Git. Используй .env.example только с безопасными демонстрационными значениями.

---

# English

A safe CLI tool for comparing .env with .env.example. It compares variable names only and never prints their values.

## Checks
- Variables required by .env.example but missing from .env.
- Variables present in .env but absent from the example file.
- Comments and the export prefix.
- Human-readable or JSON output; --strict provides a CI-friendly exit code.

## Usage
Requires Python 3.10+.

~~~bash
python envguard.py
python envguard.py --env .env.production --example .env.example --strict
python envguard.py --json
~~~

The default paths are .env and .env.example in the current directory. Output contains key names only, never values.

## Tests
~~~bash
python -m unittest discover -s tests
~~~

Never commit real .env files. Keep example values non-sensitive.