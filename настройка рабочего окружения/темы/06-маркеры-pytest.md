# Маркеры в `pytest`

**Важность: средняя.** Нужны, когда тестов много и их требуется запускать группами.

## Регистрация

```ini
[pytest]
markers =
    smoke: быстрые базовые проверки
    regression: полный набор проверок
    slow: длительные тесты
```

## Использование

```python
import pytest

@pytest.mark.smoke
def test_healthcheck():
    assert True
```

## Запуск групп

```bash
pytest -m smoke
pytest -m "not slow"
pytest -m "smoke or regression"
pytest -m "smoke and not slow"
```

Также доступны встроенные маркеры `skip` и `xfail` для временно отключённых или известных падающих тестов.

