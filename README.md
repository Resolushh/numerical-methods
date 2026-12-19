[← Все занятия](https://github.com/Resolushh/numerical-methods/tree/main)　 /　 Практика 06

# Время и память

Эксперименты с поиском в коллекциях и созданием списка квадратов.

[Python](lesson6.py)　·　[График](membership.png)

## Запуск
```bash
python -m pip install matplotlib
python lesson6.py
```

## 1. Поиск в list и set

Искал `-1`. Взял минимум из 5 замеров по 1000 проверок. Поиск в списке вырос с 0.59 до 59.55 мкс, у `set` остался около 0.019 мкс.

![Вывод задачи 1](output_task_1.png)

![Время поиска](membership.png)

## 2. Список квадратов

На миллионе чисел списочное включение заняло 45 мс, `append` 52 мс, `map + lambda` 67 мс. Пиковая память у всех около 38.6 МиБ.

![Вывод задачи 2](output_task_2.png)

![Время и память для списка квадратов](squares.png)

---

[← 05. Векторизация и агрегатные операции](https://github.com/Resolushh/numerical-methods/tree/lesson_5)　·　[07. Матричные преобразования →](https://github.com/Resolushh/numerical-methods/tree/practice_7)
