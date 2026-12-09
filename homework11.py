from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


OUTPUT = Path(__file__).resolve().parent


def jacobi(A, b, eps=1e-10, max_iter=1000, x0=None):
    """Одновременное обновление всех координат по предыдущей итерации."""
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    x = np.zeros_like(b) if x0 is None else np.array(x0, dtype=float)
    diagonal = np.diag(A)
    if np.any(np.abs(diagonal) < 1e-15):
        raise ValueError("Нулевой диагональный элемент")

    off_diagonal = A - np.diag(diagonal)
    initial_residual = np.linalg.norm(A @ x - b)
    journal = []
    for k in range(1, max_iter + 1):
        next_x = (b - off_diagonal @ x) / diagonal
        residual = np.linalg.norm(A @ next_x - b)
        step = np.linalg.norm(next_x - x)
        journal.append((k, residual, step))
        if residual < eps:
            return next_x, journal, "ok"
        if not np.isfinite(residual) or residual > 1e6 * max(initial_residual, eps):
            return next_x, journal, "diverged"
        x = next_x
    return x, journal, "max_iter"


def check_dominance(A):
    diagonal = np.abs(np.diag(A))
    others = np.abs(A).sum(axis=1) - diagonal
    print("Строка   |a_ii|   Сумма остальных   Строгое преобладание")
    for row, (d, s) in enumerate(zip(diagonal, others), start=1):
        print(f"{row:6} {d:8g} {s:17g}   {d > s}")
    iteration_matrix = np.eye(len(A)) - A / np.diag(A)[:, None]
    radius = np.max(np.abs(np.linalg.eigvals(iteration_matrix)))
    print(f"Спектральный радиус: {radius:.9f}")


def plot_history(axis, journal, column, label):
    values = np.asarray(journal)
    axis.semilogy(values[:, 0], np.ma.masked_less_equal(values[:, column], 0), label=label)
    axis.set_xlabel("Итерация")
    axis.set_ylabel("Невязка (2-норма)" if column == 1 else "Шаг (2-норма)")
    axis.grid(alpha=0.25)


def save_figure(fig, axes, filename):
    for axis in axes:
        axis.legend()
    fig.savefig(OUTPUT / filename, dpi=150)
    plt.close(fig)


def poisson():
    fig, axes = plt.subplots(1, 3, figsize=(13, 4), layout="constrained")
    dense_grid = np.linspace(0, 1, 300)
    axes[0].plot(dense_grid, dense_grid * (1 - dense_grid) / 2, label="Точное решение")
    axes[0].set(xlabel="x", ylabel="u(x)")
    rows = []
    for n in (20, 50):
        print(f"\nЗадача 1, n = {n}")
        h = 1 / (n + 1)
        nodes = np.arange(1, n + 1) * h
        edge = np.diag(np.ones(n - 1), k=1)
        A = (2 * np.eye(n) - edge - edge.T) / h**2
        b = np.ones(n)
        row, col = np.indices(A.shape)
        print("Трёхдиагональная:", np.all(A[np.abs(row - col) > 1] == 0))
        check_dominance(A)
        x, journal, status = jacobi(A, b, eps=1e-8, max_iter=20000)
        error = np.max(np.abs(x - nodes * (1 - nodes) / 2))
        rows.append((n, status, len(journal), error, journal[-1][1]))
        axes[0].plot(nodes, x, ".", markersize=3, label=f"Якоби, n={n}")
        for column in (1, 2):
            plot_history(axes[column], journal, column, f"n={n}")
    print("\nn | Статус | Итераций | Максимальная ошибка | Невязка")
    for n, status, count, error, residual in rows:
        print(f"{n} | {status} | {count} | {error:.3e} | {residual:.3e}")
    save_figure(fig, axes, "poisson.png")


def row_order_experiment():
    A = np.array([[1, 2, -3, 1], [4, -1, 1, 2], [2, 3, 1, -1], [1, -2, 3, 5]])
    b = np.array([5, 0, 10, 3])
    cases = {
        "Исходный порядок": [0, 1, 2, 3],
        "Перестановка из задания": [1, 0, 3, 2],
        "Порядок 2, 3, 1, 4": [1, 2, 0, 3],
    }
    fig, axes = plt.subplots(1, 2, figsize=(12, 4), layout="constrained")
    for label, order in cases.items():
        print(f"\nЗадача 2, {label}")
        matrix, rhs = A[order], b[order]
        check_dominance(matrix)
        _, journal, status = jacobi(matrix, rhs, max_iter=500)
        print(f"{status} | {len(journal)} итераций | невязка {journal[-1][1]:.3e}")
        for column, axis in enumerate(axes, start=1):
            plot_history(axis, journal, column, label)
    save_figure(fig, axes, "row-order.png")

    order = cases["Порядок 2, 3, 1, 4"]
    matrix, rhs = A[order], b[order]
    starts = {
        "Нули": np.zeros(4),
        "Единицы": np.ones(4),
        "Случайный вектор": np.random.default_rng(0).normal(size=4),
    }
    print("\nНачальное приближение | Статус | Итераций | Невязка")
    for name, start in starts.items():
        x, journal, status = jacobi(matrix, rhs, max_iter=500, x0=start)
        print(f"{name} | {status} | {len(journal)} | {journal[-1][1]:.3e}")
    print("Решение Якоби:", x)
    print("Решение NumPy:", np.linalg.solve(A, b))


if __name__ == "__main__":
    poisson()
    row_order_experiment()
