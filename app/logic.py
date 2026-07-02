"""Чистая бизнес-логика приложения (без веба).

Именно её мы будем покрывать юнит-тестами: функции здесь
детерминированные, быстрые и не зависят от HTTP/сети.
"""

import re


def slugify(text: str) -> str:
    """Превращает произвольную строку в URL-совместимый слаг.

    Примеры:
        "Hello World"      -> "hello-world"
        "  Привет, Мир!  " -> "privet-mir"  (нет — кириллицу пока не транслитерируем)
        "Multiple   spaces"-> "multiple-spaces"
    """
    text = text.strip().lower()
    # оставляем только буквы/цифры латиницы и пробелы
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    # схлопываем любые пробелы/дефисы в один дефис
    text = re.sub(r"[\s-]+", "-", text)
    return text.strip("-")


def word_count(text: str) -> int:
    """Считает количество слов в строке."""
    return len(text.split())




def char_count(text: str) -> int:
    """Считает количество символов без учёта пробелов."""
    return len(text.replace(" ", ""))
