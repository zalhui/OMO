# Метод опорных векторов (SVM)

import numpy as np
import matplotlib.pyplot as plt
from sklearn.svm import SVC
X = np.array([
    (4.9, 3.3), (5.6, 4.5), (6.4, 4.3), (6.7, 5.7), (6.3, 5.0),
    (5.2, 3.9), (5.5, 3.7), (5.6, 3.6), (5.5, 3.8), (6.1, 4.7),
    (7.4, 6.1), (6.0, 5.1), (5.5, 4.4), (5.9, 5.1),
    (6.5, 5.8), (6.7, 4.4), (6.3, 5.6), (5.9, 4.8)
])

y = np.array([
    -1, -1, -1, 1, 1,
    -1, -1, -1, -1, -1,
    1, -1, -1, 1,
    1, -1, 1, -1
])

model = SVC(kernel='linear', C=1.0)
model.fit(X, y)

y_pred = model.predict(X)

errors = np.sum(y_pred != y)
error_rate = errors / len(y)

print("Количество неверных классификаций:", errors)
print("Доля неверных классификаций:", round(error_rate, 3))

w = model.coef_[0]
b = model.intercept_[0]

print("\nПараметры разделяющей линии:")
print(f"w1 = {w[0]:.4f}, w2 = {w[1]:.4f}, b = {b:.4f}")

X_pos = X[y == 1]
X_neg = X[y == -1]

plt.scatter(X_pos[:, 0], X_pos[:, 1], color='green', marker='o', label='Класс +1')
plt.scatter(X_neg[:, 0], X_neg[:, 1], color='blue', marker='x', label='Класс -1')

# Разделяющая линия: w1*x + w2*y + b = 0
x_vals = np.linspace(X[:, 0].min() - 0.5, X[:, 0].max() + 0.5, 100)
y_vals = -(w[0] * x_vals + b) / w[1]

plt.plot(x_vals, y_vals, color='red', label='SVM линия')

plt.xlabel("x1")
plt.ylabel("x2")
plt.legend()
plt.grid(True)
plt.title("Метод опорных векторов (вариант 2)")
plt.show()