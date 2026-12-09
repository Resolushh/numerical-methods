import numpy as np


def gauss_solve(A, b, pivoting=True, eps=1e-12):
    """Прямой ход с журналом и обратная подстановка."""
    matrix = np.column_stack((A, b)).astype(float)
    n = len(b)
    swaps = 0
    print("Исходная матрица [A | b]")
    print(matrix)

    for k in range(n):
        pivot = k
        if pivoting:
            pivot = max(range(k, n), key=lambda i: abs(matrix[i, k]))
        if abs(matrix[pivot, k]) < eps:
            raise ValueError(f"Ведущий элемент в столбце {k + 1} близок к нулю")
        if pivot != k:
            matrix[[k, pivot]] = matrix[[pivot, k]]
            swaps += 1
            print(f"Перестановка строк {k + 1} и {pivot + 1}")

        print(f"Столбец {k + 1}, ведущий элемент {matrix[k, k]:.10g}")
        for i in range(k + 1, n):
            factor = matrix[i, k] / matrix[k, k]
            matrix[i, k + 1:] -= factor * matrix[k, k + 1:]
            matrix[i, k] = 0
            print(f"  R{i + 1} ← R{i + 1} − ({factor:.10g}) R{k + 1}")
        print(matrix)

    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (matrix[i, -1] - matrix[i, i + 1:n] @ x[i + 1:]) / matrix[i, i]
        print(f"Обратный ход: x{i + 1} = {x[i]:.12g}")
    return x, swaps


def compare(label, A, b):
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    diagonal = np.abs(np.diag(A))
    others = np.abs(A).sum(axis=1) - diagonal
    det = np.linalg.det(A)
    rank = np.linalg.matrix_rank(A)
    cond = np.linalg.cond(A)
    print(f"\n{label}: det = {det:.10g}, ранг = {rank}, cond₂ = {cond:.10g}")
    print("Строка   |a_ii|   Сумма остальных   Строгое преобладание")
    for i, (d, s) in enumerate(zip(diagonal, others), start=1):
        print(f"{i:6} {d:8g} {s:17g}   {d > s}")

    reference = np.linalg.solve(A, b)
    print("Решение NumPy:", reference)
    rows = []
    for pivoting in (False, True):
        variant = "С выбором" if pivoting else "Без выбора"
        print(f"\n{variant}")
        x, swaps = gauss_solve(A, b, pivoting)
        actual = A @ x
        error = np.linalg.norm(x - reference, ord=np.inf)
        matches = np.allclose(x, reference, rtol=0, atol=1e-12)
        for i, (left, right) in enumerate(zip(actual, b), start=1):
            print(f"Уравнение {i}: левая часть {left:.12g}, правая {right:.12g}")
        rows.append((variant, x, matches, swaps, error, np.max(np.abs(actual - b))))

    print("\nВариант | Решение | Совпадает с NumPy | Перестановок | Ошибка ∞ | Невязка ∞")
    for variant, x, matches, swaps, error, residual in rows:
        print(f"{variant} | {x} | {matches} | {swaps} | {error:.3e} | {residual:.3e}")
    return diagonal > others, det, cond, rows[0][4], rows[1][4]


def main():
    compare("Задача 1", [[2, 4, -2], [1, 3, 1], [3, 5, -3]], [2, 7, 1])
    rhs = [13, 11, 15]
    cases = {
        "A": [[10, 2, 1], [1, 8, 2], [2, 1, 12]],
        "B": [[1, 2, 10], [2, 8, 1], [12, 1, 2]],
    }
    summary = {name: compare(f"Задача 2, система {name}", A, rhs)
               for name, A in cases.items()}
    print("\nСистема | Строгое преобладание | det | cond₂ | Ошибка без выбора | Ошибка с выбором")
    for name, (dominance, det, cond, plain, pivoted) in summary.items():
        print(f"{name} | {dominance.all()} | {det:.8g} | {cond:.8g} | {plain:.3e} | {pivoted:.3e}")


if __name__ == "__main__":
    main()
