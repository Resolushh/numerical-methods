import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


output = Path(__file__).resolve().parent


def least_squares_linear(x, y):
    """Возвращает a, b для модели y = a*x + b."""
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)

    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
    b = (sum_y - a * sum_x) / n
    return a, b


def least_squares_weighted(x, y, w):
    sum_w = np.sum(w)
    sum_x = np.sum(w * x)
    sum_y = np.sum(w * y)
    sum_xx = np.sum(w * x * x)
    sum_xy = np.sum(w * x * y)

    a = (sum_w * sum_xy - sum_x * sum_y) / (sum_w * sum_xx - sum_x ** 2)
    b = (sum_y - a * sum_x) / sum_w
    return a, b


def metrics(y, y_pred):
    residuals = y - y_pred
    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((y - y.mean()) ** 2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(ss_res / len(y))
    return r2, rmse


# Задача 1. Взвешенный МНК

rng = np.random.default_rng(3)
n = 25
x = rng.uniform(0, 10, n)
y_true = 4 * x - 1
noise = np.concatenate([rng.normal(0, 0.5, 10), rng.normal(0, 3.0, 15)])
y = y_true + noise
sigma = np.array([0.5] * 10 + [3.0] * 15)
w = 1 / sigma ** 2

a, b = least_squares_linear(x, y)
a_w, b_w = least_squares_weighted(x, y, w)

coef = np.polyfit(x, y, deg=1)
coef_w = np.polyfit(x, y, deg=1, w=np.sqrt(w))
print("Задача 1")
print("Обычный МНК совпадает с NumPy:", np.allclose([a, b], coef, rtol=0, atol=1e-10))
print("Взвешенный МНК совпадает с NumPy:", np.allclose([a_w, b_w], coef_w, rtol=0, atol=1e-10))

y_pred = a * x + b
y_pred_w = a_w * x + b_w
residuals = y - y_pred
residuals_w = y - y_pred_w
r2, rmse = metrics(y, y_pred)
r2_w, rmse_w = metrics(y, y_pred_w)

print("Метод | a | b | R2 | RMSE")
print(f"Обычный | {a:.6f} | {b:.6f} | {r2:.6f} | {rmse:.6f}")
print(f"Взвешенный | {a_w:.6f} | {b_w:.6f} | {r2_w:.6f} | {rmse_w:.6f}")
print("Истина | 4.0 | -1.0 | - | -")

print("Метод | СКО при sigma=0.5 | СКО при sigma=3")
for name, e in [("Обычный", residuals), ("Взвешенный", residuals_w)]:
    rmse1 = np.sqrt(np.mean(e[:10] ** 2))
    rmse2 = np.sqrt(np.mean(e[10:] ** 2))
    print(f"{name} | {rmse1:.6f} | {rmse2:.6f}")

x_plot = np.linspace(0, 10, 300)
fig, axes = plt.subplots(1, 3, figsize=(15, 5))
axes[0].scatter(x[:10], y[:10], color='steelblue', alpha=0.6, label='σ = 0.5')
axes[0].scatter(x[10:], y[10:], color='crimson', alpha=0.6, marker='^', label='σ = 3.0')
axes[0].plot(x_plot, a * x_plot + b, 'r-', lw=2, label='Обычный МНК')
axes[0].plot(x_plot, a_w * x_plot + b_w, 'b--', lw=2, label='Взвешенный МНК')
axes[0].plot(x_plot, 4 * x_plot - 1, 'g:', lw=2, label='Истина')
axes[0].set_xlabel('x')
axes[0].set_ylabel('y')
axes[0].set_title('Линейная аппроксимация')
axes[0].legend()

for ax, e, title in zip(axes[1:], [residuals, residuals_w],
                        ['Обычный МНК', 'Взвешенный МНК']):
    ax.scatter(x[:10], e[:10], color='steelblue', alpha=0.6, label='σ = 0.5')
    ax.scatter(x[10:], e[10:], color='crimson', alpha=0.6, marker='^', label='σ = 3.0')
    ax.axhline(0, color='black', linestyle='--')
    ax.set_xlabel('x')
    ax.set_ylabel('остаток y - ŷ')
    ax.set_title(title)
    ax.set_ylim(-9, 9)
    ax.legend()

for ax in axes:
    ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(output / 'task1_weighted.png', dpi=150)
plt.close(fig)


# Задача 2. Полиномиальная аппроксимация

rng = np.random.default_rng(4)
n = 50
x = rng.uniform(-3, 3, n)
y_true = x ** 3 - 2 * x ** 2 + x + 5
y = y_true + rng.normal(0, 2, n)

print("\nЗадача 2")
print("Степень | R2 | RMSE | Истина")
coefficients = {}
predictions = {}
x_plot = np.linspace(-3, 3, 300)

plt.figure(figsize=(9, 6))
plt.scatter(x, y, color='black', alpha=0.6, label='наблюдения')
for degree in range(1, 6):
    coef = np.polyfit(x, y, deg=degree)
    y_pred = np.polyval(coef, x)
    coefficients[degree] = coef
    predictions[degree] = y_pred
    r2, rmse = metrics(y, y_pred)
    truth = "x^3 - 2x^2 + x + 5" if degree == 3 else "-"
    print(f"{degree} | {r2:.6f} | {rmse:.6f} | {truth}")
    plt.plot(x_plot, np.polyval(coef, x_plot), lw=2, label=f'Степень {degree}')

plt.xlabel('x')
plt.ylabel('y')
plt.title('Полиномы степеней 1-5')
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(output / 'task2_models.png', dpi=150)
plt.close()

fig, axes = plt.subplots(1, 3, figsize=(12, 4), sharey=True)
for ax, degree in zip(axes, [1, 3, 5]):
    residuals = y - predictions[degree]
    ax.scatter(x, residuals, color='crimson', alpha=0.6)
    ax.axhline(0, color='black', lw=1, linestyle='--')
    ax.set_xlabel('x')
    ax.set_ylabel('остаток y - ŷ')
    ax.set_title(f'Степень {degree}')
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(output / 'task2_residuals.png', dpi=150)
plt.close(fig)

print("Коэффициенты степени 3:", coefficients[3])
print("Коэффициенты степени 5:", coefficients[5])
print("x = 4, истина:", 4 ** 3 - 2 * 4 ** 2 + 4 + 5)
print(f"Степень 3: {np.polyval(coefficients[3], 4):.4f}")
print(f"Степень 5: {np.polyval(coefficients[5], 4):.4f}")


# Задача 3. Многомерная линейная регрессия

rng = np.random.default_rng(5)
n = 100
x1 = rng.uniform(0, 5, n)
x2 = rng.uniform(0, 5, n)
y_true = 2 * x1 + 3 * x2 + 4
y = y_true + rng.normal(0, 1, n)

X = np.column_stack([np.ones(n), x1, x2])
beta = np.linalg.solve(X.T @ X, X.T @ y)
beta_numpy = np.linalg.lstsq(X, y, rcond=None)[0]
beta_true = [4.0, 2.0, 3.0]

print("\nЗадача 3")
print("Совпадает с NumPy:", np.allclose(beta, beta_numpy, rtol=0, atol=1e-10))
print("Коэффициент | МНК | NumPy | Истина | Ошибка")
for i in range(3):
    error = abs(beta[i] - beta_true[i])
    print(f"beta{i} | {beta[i]:.6f} | {beta_numpy[i]:.6f} | {beta_true[i]:.1f} | {error:.6f}")

y_pred = X @ beta
residuals = y - y_pred
r2, rmse = metrics(y, y_pred)
print(f"R2 = {r2:.6f}")
print(f"RMSE = {rmse:.6f}")

fig, axes = plt.subplots(1, 2, figsize=(10, 5))
limits = [min(y.min(), y_pred.min()) - 1, max(y.max(), y_pred.max()) + 1]
axes[0].scatter(y_pred, y, color='steelblue', alpha=0.6)
axes[0].plot(limits, limits, 'g--', label='y = ŷ')
axes[0].set_xlabel('прогноз ŷ')
axes[0].set_ylabel('наблюдение y')
axes[0].set_title('Прогноз и наблюдение')
axes[0].set_xlim(limits)
axes[0].set_ylim(limits)
axes[0].set_aspect('equal')
axes[0].legend()

axes[1].scatter(y_pred, residuals, color='crimson', alpha=0.6)
axes[1].axhline(0, color='black', lw=1, linestyle='--')
axes[1].set_xlabel('прогноз ŷ')
axes[1].set_ylabel('остаток y - ŷ')
axes[1].set_title('График остатков')

for ax in axes:
    ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(output / 'task3_regression.png', dpi=150)
plt.close(fig)
