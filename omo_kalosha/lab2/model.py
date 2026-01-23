from typing import Optional, Tuple
import numpy as np
from numpy.typing import NDArray
import matplotlib.pyplot as plt

class BinaryClassifier:
    """
    Линейный бинарный классификатор с градиентным спуском.

    Параметры:
    -----------
    learning_rate : float, default=0.01
        Шаг обучения (learning rate) η.
    max_iter : int, default=1000
        Максимальное число итераций.
    tol : float, default=1e-4
        Точность сходимости (изменение loss).

    Атрибуты:
    ----------
    weights_ : NDArray[np.float64]
        Обученные веса ω = [ω0, ω1, ω2].
    loss_history_ : list[float]
        История значений функции потерь на итерациях.
    n_iter_ : int
        Число выполненных итераций.
    """

    def __init__(
        self,
        learning_rate: float = 0.01,
        max_iter: int = 1000,
        tol: float = 1e-4
    ) -> None:
        self.learning_rate = learning_rate
        self.max_iter = max_iter
        self.tol = tol
        self.weights_: Optional[NDArray[np.float64]] = None
        self.loss_history_: Optional[list[float]] = None
        self.n_iter_: Optional[int] = None

    def fit(
        self,
        X: NDArray[np.float64],
        y: NDArray[np.float64]
    ) -> 'BinaryClassifier':
        """
        Обучение модели градиентным спуском.

        Параметры:
        -----------
        X : NDArray, shape (n_samples, 2)
            Обучающие признаки [x1, x2].
        y : NDArray, shape (n_samples,)
            Метки классов: +1 или -1.

        Возвращает:
        ------------
        self : BinaryClassifier
            Обученная модель.
        """
        # Добавляем столбец единиц для bias (ω0)
        X_bias = np.c_[np.ones(X.shape[0]), X]  # shape (n_samples, 3)
        
        # Инициализация весов
        self.weights_ = np.zeros(3, dtype=np.float64)
        self.loss_history_ = []
        
        ln2 = np.log(2)
        
        for iter in range(self.max_iter):
            # Вычисляем отступы M_i = y_i * <ω, x_i>
            margins = y * (X_bias @ self.weights_)
            
            # Функция потерь L(M) = log2(1 + exp(-M))
            losses = np.log2(1 + np.exp(-margins))
            total_loss = np.sum(losses)
            self.loss_history_.append(float(total_loss))
            
            # Проверка сходимости
            if iter > 0 and abs(self.loss_history_[-1] - self.loss_history_[-2]) < self.tol:
                break
            
            # Градиент: ∂L/∂ω = sum_i [ -exp(-M_i) * x_i^T * y_i / ((1 + exp(-M_i)) * ln2) ]
            exp_neg_m = np.exp(-margins)
            denom = (1 + exp_neg_m) * ln2
            grad_terms = (exp_neg_m / denom)[:, np.newaxis] * y[:, np.newaxis] * X_bias
            grad = -np.sum(grad_terms, axis=0)
            
            # Обновление весов: ω -= η * grad
            self.weights_ -= self.learning_rate * grad
        
        self.n_iter_ = iter + 1
        return self

    def predict(
        self,
        X: NDArray[np.float64]
    ) -> NDArray[np.int_]:
        """
        Предсказание классов.

        Параметры:
        -----------
        X : NDArray, shape (n_samples, 2)
            Признаки для предсказания.

        Возвращает:
        ------------
        y_pred : NDArray, shape (n_samples,)
            Предсказанные метки: -1 или +1.
        """
        if self.weights_ is None:
            raise ValueError("Модель не обучена. Вызовите fit().")
        
        X_bias = np.c_[np.ones(X.shape[0]), X]
        scores = X_bias @ self.weights_
        return np.sign(scores).astype(np.int_)

    def score(
        self,
        X: NDArray[np.float64],
        y: NDArray[np.float64]
    ) -> float:
        """
        Точность классификации (accuracy).

        Параметры:
        -----------
        X : NDArray, shape (n_samples, 2)
            Тестовые признаки.
        y : NDArray, shape (n_samples,)
            Истинные метки.

        Возвращает:
        ------------
        accuracy : float
            Доля правильных предсказаний.
        """
        y_pred = self.predict(X)
        return float(np.mean(y_pred == y))

    def predict_proba(
        self,
        X: NDArray[np.float64]
    ) -> Tuple[NDArray[np.float64], NDArray[np.float64]]:
        """
        Вероятности классов через логистическую функцию.

        P(y=1|x) = 1 / (1 + exp(-<ω, x>)), P(y=-1|x) = 1 - P(y=1|x).

        Параметры:
        -----------
        X : NDArray, shape (n_samples, 2)
            Признаки.

        Возвращает:
        ------------
        P_neg, P_pos : NDArray
            Вероятности классов -1 и +1.
        """
        if self.weights_ is None:
            raise ValueError("Модель не обучена. Вызовите fit().")
        
        X_bias = np.c_[np.ones(X.shape[0]), X]
        scores = X_bias @ self.weights_
        p_pos = 1 / (1 + np.exp(-scores))
        p_neg = 1 - p_pos
        return p_neg, p_pos

    def plot_loss(self) -> None:
        """
        Отображение графика функции потерь во время обучения.

        Использует matplotlib для построения loss_history_.

        Raises:
        -------
        ValueError
            Если модель не обучена или loss_history_ недоступен.
        """
        if self.loss_history_ is None:
            raise ValueError("Модель не обучена или loss_history_ недоступен. Вызовите fit().")

        plt.figure(figsize=(10, 6))
        plt.plot(self.loss_history_)
        plt.title("Сходимость градиентного спуска (функция потерь)")
        plt.xlabel("Итерация")
        plt.ylabel("Total Loss")
        plt.grid(True)
        plt.show()