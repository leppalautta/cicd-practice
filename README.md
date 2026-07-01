# CI/CD Practice

Учебный проект для практики CI/CD на GitHub Actions.

Маленький Flask-сервис поверх чистой бизнес-логики (`slugify`), покрытый юнит-тестами.

## Запуск локально

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# тесты
pytest

# сервер
python -m app.main
# -> http://localhost:8000/health
# -> http://localhost:8000/api/slugify?text=Hello%20World
```
