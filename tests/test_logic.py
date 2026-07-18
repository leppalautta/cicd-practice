"""Юнит-тесты бизнес-логики. Их будет прогонять CI на каждый push."""

from app.logic import slugify, word_count, char_count


def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"


def test_slugify_trims_and_lowercases():
    assert slugify("  Hello World  ") == "hello-world"


def test_slugify_collapses_spaces():
    assert slugify("Multiple   spaces here") == "multiple-spaces-here"


def test_slugify_strips_punctuation():
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_empty():
    assert slugify("") == ""


def test_word_count():
    assert word_count("one two three") == 3
    assert word_count("") == 0
    
    

def test_char_count():
    assert char_count("ab cd") == 4
    assert char_count("") == 0
