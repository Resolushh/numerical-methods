# ДЗ. Векторизация и агрегатные операции

[← Все работы](https://github.com/Resolushh/numerical-methods/tree/main)

## Запуск

[Исходный код](homework5.py)

```bash
python -m pip install numpy
python homework5.py
```

## Отчёт

Для матрицы `(200_000, 5)` NumPy оказался быстрее примерно в 38 раз. `sum(axis=1)`, `max(axis=0)` и `argmax(axis=0)` заменяют два вложенных цикла.

![Вывод ДЗ 5](numpy_report_images/homework_05.jpg)
