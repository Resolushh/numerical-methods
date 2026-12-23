![Численные методы](assets/cover.svg)

[О курсе](#о-курсе)　·　[Структура репозитория](#структура-репозитория)　·　[Занятия](#занятия)　·　[Дифзачёт](https://github.com/Resolushh/numerical-methods/tree/dif_zachet)　·　[Методические материалы](#методические-материалы)　·　[Как скачать](#как-скачать)

Учебный репозиторий по численным методам. Здесь собраны домашние задания, практические работы и методические материалы курса.

<table>
  <tr><td>Студент</td><td>Зотов Владислав Сергеевич</td></tr>
  <tr><td>Группа</td><td>РПО 9/25/3</td></tr>
  <tr><td>Дисциплина</td><td>Численные методы</td></tr>
  <tr><td>Курс и учебный год</td><td>2 курс · 2026–2027</td></tr>
</table>

## О курсе

Курс посвящён приближённому решению математических задач на компьютере. В ходе занятий изучаются погрешности и устойчивость вычислений, работа с массивами и матрицами, методы решения уравнений и систем линейных уравнений, а также аппроксимация данных. Алгоритмы реализуются на Python с использованием NumPy, а результаты исследуются с помощью вычислительных экспериментов и графиков.

## Структура репозитория

- **Практические работы (`practice_*`).** Упражнения по темам занятий, исходный код и результаты вычислений.
- **Домашние задания (`lesson_*`).** Решения задач, пояснения и отчёты в README соответствующей ветки.
- **[Дифференцированный зачёт](https://github.com/Resolushh/numerical-methods/tree/dif_zachet) (`dif_zachet`).** Материалы для подготовки к зачёту.
- **Методические материалы (`materials`).** Лекции, примеры и условия заданий преподавателя.

## Занятия

По названию темы открывается ветка с пояснениями и отчётом. В последнем столбце можно сразу перейти к основным материалам.

| № | Тема | Материалы |
| :-: | :--- | :--- |
| **01** | [Погрешности вычислений и устойчивая разность корней (практика)](https://github.com/Resolushh/numerical-methods/tree/practice_1) | [Код](https://github.com/Resolushh/numerical-methods/blob/practice_1/sqrt_code.png) · [Результаты](https://github.com/Resolushh/numerical-methods/blob/practice_1/sqrt_output.png) |
| **02** | [Устойчивость алгоритма и постановка эксперимента (ДЗ)](https://github.com/Resolushh/numerical-methods/tree/lesson_2) | [Python](https://github.com/Resolushh/numerical-methods/blob/lesson_2/dz1.py) · [График](https://github.com/Resolushh/numerical-methods/blob/lesson_2/dz1_sqrt_error.png) |
| **03** | [Абсолютная и относительная погрешность, округление (ДЗ)](https://github.com/Resolushh/numerical-methods/tree/lesson_3) | [Python](https://github.com/Resolushh/numerical-methods/blob/lesson_3/dz2.py) · [График](https://github.com/Resolushh/numerical-methods/blob/lesson_3/dz2_growth_error.png) |
| **04** | [Основы NumPy (практика)](https://github.com/Resolushh/numerical-methods/tree/practice_4)<br>[Массивы NumPy (ДЗ)](https://github.com/Resolushh/numerical-methods/tree/lesson_4) | [Практика](https://github.com/Resolushh/numerical-methods/blob/practice_4/numpy_exercises.py) · [ДЗ](https://github.com/Resolushh/numerical-methods/blob/lesson_4/homework4.py) |
| **05** | [Сравнение циклов и NumPy (практика)](https://github.com/Resolushh/numerical-methods/tree/practice_5)<br>[Векторизация и агрегатные операции (ДЗ)](https://github.com/Resolushh/numerical-methods/tree/lesson_5) | [Практика](https://github.com/Resolushh/numerical-methods/blob/practice_5/compare_numpy_block1.py) · [ДЗ](https://github.com/Resolushh/numerical-methods/blob/lesson_5/homework5.py) |
| **06** | [Время и память (практика)](https://github.com/Resolushh/numerical-methods/tree/practice_6) | [Python](https://github.com/Resolushh/numerical-methods/blob/practice_6/lesson6.py) · [График](https://github.com/Resolushh/numerical-methods/blob/practice_6/membership.png) |
| **07** | [Матричные преобразования (практика)](https://github.com/Resolushh/numerical-methods/tree/practice_7) | [Python](https://github.com/Resolushh/numerical-methods/blob/practice_7/lesson7.py) · [График](https://github.com/Resolushh/numerical-methods/blob/practice_7/cloud.png) |
| **08** | [Локализация корня и метод половинного деления (ДЗ)](https://github.com/Resolushh/numerical-methods/tree/lesson_8) | [Python](https://github.com/Resolushh/numerical-methods/blob/lesson_8/homework8.py) · [График](https://github.com/Resolushh/numerical-methods/blob/lesson_8/iterations.png) |
| **09** | [Метод Ньютона и метод секущих (ДЗ)](https://github.com/Resolushh/numerical-methods/tree/lesson_9) | [Python](https://github.com/Resolushh/numerical-methods/blob/lesson_9/homework9.py) · [График](https://github.com/Resolushh/numerical-methods/blob/lesson_9/root.png) |
| **10** | [Метод Гаусса (ДЗ)](https://github.com/Resolushh/numerical-methods/tree/lesson_10) | [Python](https://github.com/Resolushh/numerical-methods/blob/lesson_10/homework10.py) · [Журнал](https://github.com/Resolushh/numerical-methods/blob/lesson_10/gauss-log.txt) |
| **11** | [Метод Якоби (ДЗ)](https://github.com/Resolushh/numerical-methods/tree/lesson_11) | [Python](https://github.com/Resolushh/numerical-methods/blob/lesson_11/homework11.py) · [График](https://github.com/Resolushh/numerical-methods/blob/lesson_11/poisson.png) |
| **12** | [Экзаменационные билеты (ознакомление)](https://github.com/Resolushh/numerical-methods/tree/lesson_12) | [Билеты](https://github.com/yaroslavrychikin-crypto/bileti/blob/main/chisel_method.pdf) |
| **13** | [Аппроксимация и метод наименьших квадратов (ДЗ)](https://github.com/Resolushh/numerical-methods/tree/lesson_13) | [Python](https://github.com/Resolushh/numerical-methods/blob/lesson_13/homework13.py) · [График](https://github.com/Resolushh/numerical-methods/blob/lesson_13/task3_regression.png) |

Среди заданий от 16 декабря в журнале приложены экзаменационные билеты и условие работы по аппроксимации. Отправлены отметка об ознакомлении и решение ДЗ 13.

## Методические материалы

[Лекции, примеры и условия заданий](https://github.com/Resolushh/numerical-methods/tree/materials) — материалы преподавателя по всем темам курса.

## Как скачать

<details>
<summary>Как открыть занятие на компьютере</summary>

Клонируйте репозиторий и выберите ветку. В примере открывается домашнее задание по методу половинного деления.

```bash
git clone https://github.com/Resolushh/numerical-methods.git
cd numerical-methods
git switch lesson_8
```

Если репозиторий уже есть на компьютере, в его каталоге достаточно выполнить `git fetch origin` и `git switch lesson_8`. Команды запуска и результаты находятся в README выбранной ветки.

</details>
