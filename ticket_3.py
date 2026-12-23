import math


def f(x):
    return x * x - 2


def secant(x0, x1, n):
    print("\nСтарт\nЗначения x на входе:", x0,"|", x1)
    for k in range(1, n + 1):
        den = f(x1) - f(x0)
        x2 = x1 - f(x1) * (x1 - x0) / den
        print("\nИтерация",k, "\nЗнаменатель:", den, "\nx:", x2)
        x0, x1 = x1, x2
    return x1

ref = math.sqrt(2)
# 1. секущие из 1 и 2, две итерации
x = secant(1, 2, 2)
print("\nОтносительная погрешность: ", abs(x - ref) / ref)

# 2. близкие старты 1 и 1.001
x = secant(1, 1.001, 2)
# 3. относительная погрешность обоих результатов
print("\nОтносительная погрешность: ", abs(x - ref) / ref)
