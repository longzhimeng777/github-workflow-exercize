# tests/test_app.py

from app.app import dedupe, add

def test_dedupe():
    assert dedupe([1, 2, 2, 3]) == [1, 2, 3]
    assert dedupe([]) == []
    assert dedupe([1, 1, 1]) == [1]

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0