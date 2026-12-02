from math import exp, log2, ceil
import matplotlib.pyplot as plt


def bisection(f, a, b, eps=1e-6, max_iter=200):
    fa, fb = f(a), f(b)
    if fa * fb >= 0:
        raise ValueError('Нужны разные знаки на концах')
    log = []
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        log.append((k, a, b, c, fc, b - a))
        if fc == 0 or (b - a < eps and abs(fc) < eps):
            return c, log
        if fa * fc < 0:
            b = c
        else:
            a, fa = c, fc
    raise RuntimeError('Достигнут лимит итераций')


def main():
    print('Задача 1')
    f = lambda x: x**3 - 2*x - 5
    eps = 1e-6
    print('f(2) =', f(2), 'f(3) =', f(3))
    root, log = bisection(f, 2, 3, eps)
    print('k | a | b | c | f(c) | b-a')
    for row in log:
        print(' | '.join(f'{v:.12g}' for v in row))
    first = next(row[0] for row in log if row[5] < eps)
    print(f'Корень: {root:.12f}, abs(f(x)): {abs(f(root)):.6e}')
    print('abs(f(x)) < eps:', abs(f(root)) < eps)
    print('Первая строка с b-a < eps:', first)
    print('Теория log2(1/eps):', log2(1/eps))
    print('Делений интервала:', len(log) - 1)

    print('\nЗадача 2')
    f = lambda x: x**3 - 4*x
    print('x | f(x)')
    for i in range(-6, 7):
        x = i / 2
        print(f'{x:.1f} | {f(x):.6g}')
    print('\nИнтервал | f(a) | f(b) | Численный корень | Аналитический | Ошибка | Итераций')
    for a, b, exact in [(-2.5, -1.5, -2), (-0.5, 0.5, 0), (1.5, 2.5, 2)]:
        root, log = bisection(f, a, b, 1e-8)
        print(f'[{a}, {b}] | {f(a)} | {f(b)} | {root:.10f} | '
              f'{exact} | {abs(root-exact):.3e} | {len(log)}')
    root, log = bisection(f, -3, 3, 1e-8)
    print(f'На [-3, 3]: корень {root}, итераций {len(log)}')

    print('\nЗадача 3')
    f = lambda x: exp(x) - 3*x
    print('f(0) =', f(0), 'f(1) =', f(1))
    tolerances = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
    counts = []
    print('eps | Итераций | Длина интервала | abs(f(x)) | log2(1/eps) | ceil(log2(1/eps))')
    for eps in tolerances:
        root, log = bisection(f, 0, 1, eps)
        counts.append(len(log))
        print(f'{eps:.0e} | {len(log)} | {log[-1][5]:.6e} | '
              f'{abs(f(root)):.6e} | {log2(1/eps):.6f} | {ceil(log2(1/eps))}')
    plt.semilogx(tolerances, counts, 'o-')
    plt.xlabel('eps')
    plt.ylabel('Итераций')
    plt.show()


if __name__ == '__main__':
    main()
