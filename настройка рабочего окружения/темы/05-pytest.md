# Тестирование с `pytest`

**Важность: высокая.** Тесты помогают быстро находить регрессии и проверять код после изменений.

## Имена и структура

```text
project/
├── tests/
│   └── test_math.py
├── pytest.ini
└── conftest.py
```

Файлы тестов обычно называются `test_*.py`, а функции — `test_*`.

## Проверки через `assert`

```python
def test_addition():
    assert 2 + 3 == 5
    assert 'python' in 'learn python'
    assert isinstance(10, int)
```

## Запуск

```bash
pytest
pytest tests/
pytest tests/test_math.py
pytest tests/test_math.py::test_addition
```

## Пример `pytest.ini`

```ini
[pytest]
python_files = test_*.py
python_functions = test_*
addopts = -vv -p no:cacheprovider
```
