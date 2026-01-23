import numpy as np
from typing import Tuple, Optional

class PolynomialRegression:
    """
    Полиномиальная регрессия 13-й степени с L2-регуляризацией (Ridge).
    Аппроксимация: a(x) = ω₀ + Σ ωᵢ xⁱ, i=1..13
    """
    
    def __init__(self, degree: int = 13):
        self.degree = degree
        self.weights: Optional[np.ndarray] = None
    
    def _polynomial_features(self, X: np.ndarray) -> np.ndarray:
        """
        Преобразование x в полиномиальную матрицу [1, x, x², ..., x^degree]
        """
        n_samples = X.shape[0]
        X_poly = np.ones((n_samples, self.degree + 1))
        for i in range(1, self.degree + 1):
            X_poly[:, i] = X**i
        return X_poly
    
    def generate_data(self, start: float = 0.0, end: float = 10.0, step: float = 0.1) -> Tuple[np.ndarray, np.ndarray]:
        """
        Генерация данных: y(x) = 1/(10 + x³), x ∈ [start, end] с шагом step
        """
        x = np.arange(start, end + step, step)
        y = 1 / (10 + x**3)
        return x, y
    
    def split_data(self, x: np.ndarray, y: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """
        Разделение на обучающую (четные индексы) и тестовую (нечетные)
        """
        train_mask = np.arange(len(x)) % 2 == 0
        x_train, y_train = x[train_mask], y[train_mask]
        x_test, y_test = x[~train_mask], y[~train_mask]
        return x_train, x_test, y_train, y_test
    
    def fit(self, x_train: np.ndarray, y_train: np.ndarray, lambda_reg: float = 0.0) -> 'PolynomialRegression':
        """
        Обучение модели.
        ω = (XᵀX + λI)^(-1) XᵀY
        """
        X = self._polynomial_features(x_train)
        
        # Добавление L2-регуляризации
        lambda_reg_matrix = lambda_reg * np.eye(self.degree + 1)
        XtX = X.T @ X + lambda_reg_matrix
        XtY = X.T @ y_train
        
        self.weights = np.linalg.solve(XtX, XtY)
        return self
    
    def predict(self, x: np.ndarray) -> np.ndarray:
        """
        Прогноз: a(x) = X_poly @ ω
        """
        if self.weights is None:
            raise ValueError('Модель не обучена. Вызовите fit() сначала.')
        
        X_poly = self._polynomial_features(x)
        return X_poly @ self.weights

def true_function(x: np.ndarray) -> np.ndarray:
    """
    Истинная функция для сравнения: y(x) = 1/(10 + x³)
    """
    return 1 / (10 + x**3)