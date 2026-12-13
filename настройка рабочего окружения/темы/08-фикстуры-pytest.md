# Фикстуры в `pytest`

**Важность: высокая.** Фикстуры подготавливают общие данные и ресурсы для тестов, а затем освобождают их.

## Простая фикстура

```python
# conftest.py
import pytest

@pytest.fixture
def sample_data():
    return [1, 2, 3]

# test_math.py
def test_length(sample_data):
    assert len(sample_data) == 3
```

Файл `conftest.py` позволяет использовать фикстуры в тестах без явного импорта.

## Подготовка и очистка через `yield`

```python
@pytest.fixture
def temporary_resource():
    resource = create_resource()
    yield resource
    resource.close()
```

Код до `yield` выполняется до теста, код после — после теста, даже если тест завершился ошибкой.

## Области видимости

- `function` — новая фикстура для каждого теста; значение по умолчанию.
- `module` — один раз на файл тестов.
- `session` — один раз за весь запуск `pytest`.

