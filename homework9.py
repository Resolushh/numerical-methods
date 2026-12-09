from math import cos, sin
from decimal import Decimal
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


def newton(f, df, x, eps=1e-10, max_iter=100):
    log = []
    for i in range(1, max_iter + 1):
        fx, dfx = f(x), df(x)
        if dfx == 0:
            return None, log
        y = x - fx / dfx
        log.append((i, x, fx, dfx, y, y - x))
        if abs(y - x) < eps or abs(fx) < eps:
            return y, log
        x = y
    return None, log


def secant(f, a, b, eps=1e-10, max_iter=100):
    log = []
    for i in range(1, max_iter + 1):
        fa, fb = f(a), f(b)
        if fb == fa:
            return None, log
        c = b - fb * (b - a) / (fb - fa)
        log.append((i, a, b, fb, c, c - b))
        if abs(c - b) < eps or abs(fb) < eps:
            return c, log
        a, b = b, c
    return None, log


def bisection(f, a, b, eps=1e-10):
    if f(a) * f(b) > 0:
        raise ValueError('Нет смены знака')
    log = []
    while True:
        c = (a + b) / 2
        log.append((len(log) + 1, a, b, c, f(c), b - a))
        if f(c) == 0 or b - a < eps:
            return c, log
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c


def show(cases):
    print('Метод | Старт | Корень | Итераций')
    for name, start, (root, log) in cases:
        answer = 'не сошёлся' if root is None else f'{root:.12f}'
        print(f'{name} | {start} | {answer} | {len(log)}')
    headers = {'Ньютон': "n | x | f(x) | f'(x) | новый x | шаг",
               'Секущие': 'n | x0 | x1 | f(x1) | новый x | шаг',
               'Бисекция': 'n | a | b | c | f(c) | b-a'}
    for name, start, (_, log) in cases:
        print(f'\n{name}, старт {start}\n{headers[name]}')
        for row in log:
            print(' | '.join(f'{v:.12g}' for v in row))


def main():
    print('Задача 1')
    f = lambda x: x**3 - 2*x - 5
    df = lambda x: 3*x**2 - 2
    print('f(2) =', f(2), 'f(3) =', f(3))
    rb, rs, rn = bisection(f, 2, 3), secant(f, 2, 3), newton(f, df, 2)
    show([('Бисекция', '[2, 3]', rb), ('Секущие', '2, 3', rs), ('Ньютон', '2', rn)])
    print('Отношение итераций:', len(rb[1]) / len(rn[1]))
    roots = [rb[0], rs[0], rn[0]]
    print('Разброс корней:', max(roots) - min(roots))

    print('\nЗадача 2')
    f = lambda x: x**3 - 2*x + 2
    df = lambda x: 3*x**2 - 2
    result = newton(f, df, -2)
    show([('Ньютон', '0', newton(f, df, 0, max_iter=10)),
          ('Ньютон', '-2', result),
          ('Секущие', '-2, -1', secant(f, -2, -1)),
          ('Бисекция', '[-2, -1]', bisection(f, -2, -1))])
    x = np.linspace(-3, 3, 500)
    plt.plot(x, f(x))
    plt.axhline(0, color='black', linewidth=1)
    root, _ = result
    plt.plot(root, f(root), 'ro')
    plt.xlabel('x')
    plt.ylabel('f(x)')
    plt.title('f(x) = x³ − 2x + 2')
    plt.savefig(Path(__file__).with_name('root.png'))

    print('\nЗадача 3')
    f = lambda x: cos(x) - 0.5*x
    df = lambda x: -sin(x) - 0.5
    print('f(0) =', f(0), 'f(2) =', f(2))
    show([('Бисекция', '[0, 2]', bisection(f, 0, 2)),
          ('Ньютон', '1', newton(f, df, 1)), ('Секущие', '0, 2', secant(f, 0, 2))])
    print('\nk | Корень | Итераций Ньютона (x0 = 1)')
    for k in (0.5, 1, 2, 5):
        root, log = newton(lambda x: cos(x) - k*x, lambda x: -sin(x) - k, 1)
        print(f'{k} | {root:.12f} | {len(log)}')
    exact = Decimal('1.02986652932225882760211851687382463515')
    print('\neps | Итераций | Фактическая ошибка (k = 0.5, x0 = 1)')
    for eps in (1e-4, 1e-8, 1e-12):
        root, log = newton(f, df, 1, eps)
        error = abs(Decimal.from_float(root) - exact)
        print(f'{eps:.0e} | {len(log)} | {error:.6E}')
    plt.show()


if __name__ == '__main__':
    main()
