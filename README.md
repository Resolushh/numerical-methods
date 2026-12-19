[← Все занятия](https://github.com/Resolushh/numerical-methods/tree/main)　 /　 ДЗ 05

# Векторизация и агрегатные операции

Сравнение циклов и NumPy при вычислении сумм строк и максимумов столбцов.

[Python](homework5.py)　·　[Результаты](numpy_report_images/homework_05.jpg)

## Запуск
```bash
python -m pip install numpy
python homework5.py
```

## Отчёт

Для матрицы `(200_000, 5)` NumPy оказался быстрее примерно в 38 раз. `sum(axis=1)`, `max(axis=0)` и `argmax(axis=0)` заменяют два вложенных цикла.

![Вывод ДЗ 5](numpy_report_images/homework_05.jpg)

---

[← 05. Сравнение циклов и NumPy](https://github.com/Resolushh/numerical-methods/tree/practice_5)　·　[06. Время и память →](https://github.com/Resolushh/numerical-methods/tree/practice_6)
