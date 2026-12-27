# Практика. Lambda-функции

## 1. Два обращения

Сначала поздороваться с каждым из шести человек, затем попрощаться со всеми в том же порядке.

```python
people = ['Антон', 'Соня', 'Коля', 'Женя', 'Тоня', 'Стёпа']


def say_to_all(func, sequence):
    for item in sequence:
        func(item)


say_to_all(lambda name: print(f'Привет, {name}!'), people)
say_to_all(lambda name: print(f'До завтра, {name}!'), people)
```

## 2. Приветствие по первой букве

Для Сони и Стёпы использовать «Здравствуй», для остальных — «Привет». С тем же списком и функцией заменить оба вызова одним.

```python
say_to_all(
    lambda name: print(
        f'Здравствуй, {name}!' if name.startswith('С') else f'Привет, {name}!'
    ),
    people
)
```
