from src.tasks.calculator import calculate


def test_add():
    assert calculate(2, 3, "add") == 5


def test_sub():
    assert calculate(5, 3, "sub") == 2
