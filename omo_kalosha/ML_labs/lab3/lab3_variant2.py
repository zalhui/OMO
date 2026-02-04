# Лабораторная работа №3
# Вариант 2
# Бинарная классификация методом градиентного спуска
# Квадратичная функция потерь

import numpy as np
import matplotlib.pyplot as plt

# ===== ДАННЫЕ ВАРИАНТА 2 =====
data_x = np.array([
    (4.9, 3.3), (5.6, 4.5), (6.4, 4.3), (6.7, 5.7), (6.3, 5.0),
    (5.2, 3.9), (5.5, 3.7), (5.6, 3.6), (5.5, 3.8), (6.1, 4.7),
    (7.4, 6.1), (6.0, 5.1), (5.5, 4.4), (5.9, 5.1)
])

data_y = np.array([
    -1, -1, -1, 1, 1,
    -1, -1, -1, -1, -1,
    1, -1, -1, 1
])

# ===== НАЧАЛЬНЫЕ ВЕСА =====
w0 = 0.0
w1 = 0.0
w2 = 1.0

# Шаги обучения
lr_w0 = 0.01
lr_w1 = 0.001
lr_w2 = 0.001

epochs = 2000

# ===== ГРАДИЕНТНЫЙ СПУСК =====
for epoch in range(epochs):
    for i in range(len(data_x)):
        x1, x2 = data_x[i]
        y = data_y[i]

        margin = y * (w0 + w1 * x1 + w2 * x2)

        # Производная квадратичной функции потерь
        dL_dM = -2 * (1 - margin)

        # Градиенты
        w0 -= lr_w0 * dL_dM * y
        w1 -= lr_w1 * dL_dM * y * x1
        w2 -= lr_w2 * dL_dM * y * x2

# ===== ВЫВОД ВЕСОВ =====
print("Обученные веса:")
print(f"w0 = {w0:.4f}")
print(f"w1 = {w1:.4f}")
print(f"w2 = {w2:.4f}")

# ===== ВИЗУАЛИЗАЦИЯ =====
x_pos = data_x[data_y == 1]
x_neg = data_x[data_y == -1]

plt.scatter(x_pos[:, 0], x_pos[:, 1], marker='o', label='Класс +1')
plt.scatter(x_neg[:, 0], x_neg[:, 1], marker='x', label='Класс -1')

# Разделяющая линия: w0 + w1*x + w2*y = 0
x_vals = np.linspace(4.5, 7.5, 100)
y_vals = -(w0 + w1 * x_vals) / w2

plt.plot(x_vals, y_vals, label='Разделяющая линия')

plt.xlabel("x1")
plt.ylabel("x2")
plt.legend()
plt.grid(True)
plt.show()