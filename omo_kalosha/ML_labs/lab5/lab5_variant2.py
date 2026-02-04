# Наивный байесовский классификатор (Gaussian NB)

import numpy as np
import matplotlib.pyplot as plt
from sklearn.naive_bayes import GaussianNB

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

model = GaussianNB()
model.fit(X, y)

y_pred = model.predict(X)

errors = np.sum(y_pred != y)
error_rate = errors / len(y)

print("Количество неверных классификаций:", errors)
print("Доля неверных классификаций:", round(error_rate, 3))

X_pos = X[y == 1]
X_neg = X[y == -1]

plt.scatter(X_pos[:, 0], X_pos[:, 1],
            color='green', marker='o', label='Класс +1')
plt.scatter(X_neg[:, 0], X_neg[:, 1],
            color='blue', marker='x', label='Класс -1')

plt.xlabel("x1")
plt.ylabel("x2")
plt.title("Наивный байесовский классификатор (вариант 2)")
plt.legend()
plt.grid(True)
plt.show()