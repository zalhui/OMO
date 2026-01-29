"""
DataServer — класс для загрузки и предобработки набора писем spam_ham_dataset

Функциональность:
- гибкая загрузка CSV (поддерживает разные имена колонок для текста/метки)
- приведение текста к нижнему регистру и удаление пунктуации
- разбиение на train/test
- кодирование меток (LabelEncoder) обучаемое на тренировочной выборке
- TF-IDF: fit на тренировочной выборке и transform на тестовой (чтобы избежать data leakage)
- метод для снижения размерности (TruncatedSVD) обучаемый на тренировочных данных

Использование:
from omo_kalosha.lab5.data_server import DataServer
srv = DataServer(csv_path='omo_kalosha/lab5/spam_ham_dataset.csv')
X_train, X_test, y_train, y_test = srv.load_and_prepare()
# затем можно вызвать srv.fit_pca(variance=0.95) чтобы сократить размерность
"""
from __future__ import annotations

import re
from typing import Optional, Tuple, Any

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.decomposition import TruncatedSVD


class DataServer:
    """Класс-пайплайн для загрузки и предобработки данных спам/хам.

    Основные этапы:
    1) load_dataset() — загрузка CSV и определение колонок (текст/метка)
    2) preprocess_texts() — чистка текста (lower + removal punctuation)
    3) split() — разделение на train/test
    4) fit_vectorizer_and_encode_labels() — TF-IDF fit на train, transform на test; LabelEncoder fit на train
    5) fit_pca() — TruncatedSVD fit на тренировочных векторах и transform для обоих наборов

    Объекты vectorizer, label_encoder, svd сохраняются внутри экземпляра.
    """

    def __init__(
        self,
        csv_path: str = "omo_kalosha/lab5/spam_ham_dataset.csv",
        test_size: float = 0.2,
        random_state: int = 42,
        max_features: Optional[int] = None,
    ) -> None:
        self.csv_path = csv_path
        self.test_size = test_size
        self.random_state = random_state
        self.max_features = max_features

        # внутренние состояния
        self.df: Optional[pd.DataFrame] = None
        self.vectorizer: Optional[TfidfVectorizer] = None
        self.label_encoder: Optional[LabelEncoder] = None
        self.svd: Optional[TruncatedSVD] = None

        self._raw_text_col: Optional[str] = None
        self._raw_label_col: Optional[str] = None

        # данные после операций
        self.X_train: Any = None
        self.X_test: Any = None
        self.y_train: Any = None
        self.y_test: Any = None

        # регулярка для удаления пунктуации
        self._punct_re = re.compile(r"[^\w\s]", flags=re.UNICODE)

    def _detect_columns(self, df: pd.DataFrame) -> Tuple[str, str]:
        """Попытаться автоматически определить колонки с текстом и меткой.

        Ищем общие имена: для текста — ('text','message','v2','message_body','body','content'),
        для метки — ('label','v1','class','target').
        """
        text_candidates = ["text", "message", "v2", "message_body", "body", "content"]
        label_candidates = ["label", "v1", "class", "target", "labelled"]

        cols = [c.lower() for c in df.columns]

        text_col = None
        label_col = None

        for cand in text_candidates:
            if cand in cols:
                text_col = df.columns[cols.index(cand)]
                break

        for cand in label_candidates:
            if cand in cols:
                label_col = df.columns[cols.index(cand)]
                break

        # Фоллбэк: если ровно 2 колонки — считаем первой текстом, второй меткой
        if text_col is None or label_col is None:
            if df.shape[1] == 2:
                text_col, label_col = df.columns[0], df.columns[1]

        if text_col is None or label_col is None:
            raise ValueError(
                "Не удалось автоматически определить колонки текста и метки. "
                f"Колонки файла: {list(df.columns)}. Переименуйте их в 'text' и 'label' или укажите файл с ожидаемыми названиями."
            )

        return text_col, label_col

    def _clean_text(self, txt: str) -> str:
        """Привести текст к нижнему регистру и удалить пунктуацию."""
        if not isinstance(txt, str):
            txt = str(txt)
        txt = txt.lower().strip()
        txt = self._punct_re.sub("", txt)
        txt = re.sub(r"\s+", " ", txt)
        return txt

    def load_dataset(self) -> pd.DataFrame:
        """Загрузить CSV и сохранить рабочий DataFrame с двумя колонками: текст и метка."""
        df = pd.read_csv(self.csv_path)
        text_col, label_col = self._detect_columns(df)
        self.df = df[[text_col, label_col]].copy()
        self._raw_text_col = text_col
        self._raw_label_col = label_col
        return self.df

    def preprocess_texts(self) -> pd.Series:
        """Вернуть Series с очищенными текстами. Требует предварительного load_dataset()."""
        if self.df is None:
            raise RuntimeError("Dataset not loaded. Call load_dataset() first.")
        return self.df[self._raw_text_col].astype(str).apply(self._clean_text)

    def split(self) -> None:
        """Разделить данные на тренировочную и тестовую части (по очищенным текстам)."""
        if self.df is None:
            raise RuntimeError("Dataset not loaded. Call load_dataset() first.")

        texts = self.preprocess_texts()
        labels = self.df[self._raw_label_col]

        X_train_texts, X_test_texts, y_train_raw, y_test_raw = train_test_split(
            texts,
            labels,
            test_size=self.test_size,
            random_state=self.random_state,
            stratify=labels if len(labels.unique()) > 1 else None,
        )

        self.X_train_texts = X_train_texts.reset_index(drop=True)
        self.X_test_texts = X_test_texts.reset_index(drop=True)
        self.y_train_raw = y_train_raw.reset_index(drop=True)
        self.y_test_raw = y_test_raw.reset_index(drop=True)

    def fit_vectorizer_and_encode_labels(self) -> None:
        """Обучить TF-IDF на тренировочной выборке и преобразовать тренировочные и тестовые тексты.

        Результат сохраняется в self.X_train, self.X_test (разреженные матрицы) и self.y_train, self.y_test.
        """
        if not hasattr(self, "X_train_texts"):
            raise RuntimeError("Data not split. Call split() first.")

        self.vectorizer = TfidfVectorizer(
            max_features=5000,           # Ограничим словарь
            min_df=2,                    # Слова должны встречаться минимум в 2 документах
            max_df=0.9,                  # Игнорируем слишком частые слова (90% документов)
            ngram_range=(1, 2),          # Учитываем и словосочетания
            sublinear_tf=True           # Логарифмическое масштабирование
        )
        self.X_train = self.vectorizer.fit_transform(self.X_train_texts)
        self.X_test = self.vectorizer.transform(self.X_test_texts)

        self.label_encoder = LabelEncoder()
        self.label_encoder.fit(self.y_train_raw)
        self.y_train = self.label_encoder.transform(self.y_train_raw)
        self.y_test = self.label_encoder.transform(self.y_test_raw)

    def load_and_prepare(self) -> Tuple[Any, Any, Any, Any]:
        """Удобный метод: выполнить все шаги (load -> split -> vectorize & encode) и вернуть данные."""
        self.load_dataset()
        self.split()
        self.fit_vectorizer_and_encode_labels()
        return self.X_train, self.X_test, self.y_train, self.y_test

    def get_vectorizer(self) -> Optional[TfidfVectorizer]:
        return self.vectorizer

    def get_label_encoder(self) -> Optional[LabelEncoder]:
        return self.label_encoder

    def get_svd(self) -> Optional[TruncatedSVD]:
        return self.svd


if __name__ == "__main__":
    # краткая демонстрация (не выполняется при импорте)
    srv = DataServer()
    X_train, X_test, y_train, y_test = srv.load_and_prepare()
    print("Shapes (after TF-IDF):", getattr(X_train, "shape", None), getattr(X_test, "shape", None))
