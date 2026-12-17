# CI/CD проекта PR-1

## Назначение

GitHub Actions автоматически проверяет проект при каждом `push` в ветку, при открытии или обновлении Pull Request в `main`, при публикации тега `v*` и при ручном запуске workflow.

## Состав workflow

Файл конфигурации: `.github/workflows/main.yml`.

1. **Ruff (lint)** — проверка синтаксических ошибок, неиспользуемых импортов и порядка импортов.
2. **Unit tests + coverage** — модульные тесты и покрытие модулей `calculator.py`, `stats.py`, `text_utils.py`; отчёты `junit.xml` и `coverage.xml` сохраняются как артефакт `test-reports`.
3. **Integration test: main.py** — запуск `main.py` отдельным процессом и проверка результата совместной работы модулей.
4. **Build application archive** — компиляция Python-файлов, smoke-test и архив `pr-1-source.tar.gz`.
5. **Generate project documentation** — генерация HTML-документации модулей `calculator`, `stats`, `text_utils` при помощи `pdoc`; HTML сохраняется как артефакт `project-documentation`.

Генерация документации выполняется независимо от сборки: при неуспешном тесте отчёт о документации всё равно может быть получен. Артефакт HTML не коммитится обратно в репозиторий, чтобы не создавать циклические запуски CI.

## Локальный запуск

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux/macOS:
source .venv/bin/activate

python -m pip install -r requirements-dev.txt
ruff check .
python -m pytest -v -m "not integration" --cov=calculator --cov=stats --cov=text_utils --cov-report=term-missing
python -m pytest -v -m integration
python -m compileall -q calculator.py main.py stats.py text_utils.py tests
python main.py
python -m pip install "pdoc>=16,<17"
pdoc ./calculator.py ./stats.py ./text_utils.py -o ./docs/site