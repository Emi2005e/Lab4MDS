import pytest
from hypothesis import given, assume, strategies as st
from utils import clamp, merge_sorted, parse_pair, unique_sorted

# --- Teste Unitare (Exercițiile inițiale) ---
def test_clamp():
    assert clamp(5, 0, 10) == 5    # inauntru
    assert clamp(-5, 0, 10) == 0   # sub
    assert clamp(15, 0, 10) == 10  # peste
    assert clamp(0, 0, 10) == 0    # pe limita de jos
    assert clamp(10, 0, 10) == 10  # pe limita de sus

def test_merge_sorted():
    assert merge_sorted([1, 3], [2, 4]) == [1, 2, 3, 4] # normal
    assert merge_sorted([], [1, 2]) == [1, 2]           # prima goala
    assert merge_sorted([1, 2], []) == [1, 2]           # a doua goala
    assert merge_sorted([1, 2, 2], [2, 3]) == [1, 2, 2, 2, 3] # duplicate

def test_parse_pair():
    assert parse_pair("1:2") == (1, 2)
    with pytest.raises(ValueError):
        parse_pair("hello")
    with pytest.raises(ValueError):
        parse_pair("1:2:3")

def test_unique_sorted():
    assert unique_sorted([3, 1, 2, 3, 1]) == [1, 2, 3]

# --- Teste de Proprietăți (Hypothesis) ---
@given(st.integers(), st.integers(), st.integers())
def test_clamp_in_bounds(x, lo, hi):
    assume(lo <= hi)
    result = clamp(x, lo, hi)
    assert lo <= result <= hi
    assert clamp(result, lo, hi) == result # idempotence

@given(st.lists(st.integers()).map(sorted), st.lists(st.integers()).map(sorted))
def test_merge_sorted_properties(a, b):
    result = merge_sorted(a, b)
    assert len(result) == len(a) + len(b)
    assert result == sorted(a + b)
