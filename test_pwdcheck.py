"""Existing tests for the baseline pwdcheck module."""
from pwdcheck import (
    length_score,
    has_digit,
    has_symbol,
    strength,
    is_common_password,
)


def test_length_score():
    assert length_score("abc") == 0
    assert length_score("abcdefgh") == 1
    assert length_score("abcdefghijkl") == 2


def test_has_digit():
    assert has_digit("abc1") is True
    assert has_digit("abc") is False


def test_has_symbol():
    assert has_symbol("abc!") is True
    assert has_symbol("abc") is False


def test_strength_weak():
    assert strength("abc") == "weak"


def test_strength_strong():
    # length=2 (>=12) + digit=1 + symbol=1 => score 4 => strong
    assert strength("abcdefghijkl1!") == "strong"


# --- New tests: common-password blacklist ---------------------------------

def test_is_common_password_hit():
    assert is_common_password("password") is True
    assert is_common_password("password123") is True
    assert is_common_password("Password123") is True
    assert is_common_password("qwerty") is True
    assert is_common_password("QWERTY") is True


def test_is_common_password_miss():
    assert is_common_password("xK9!qw2zLm") is False
    assert is_common_password("") is False


def test_strength_downgraded_by_blacklist():
    # Without the blacklist branch, "Password123" scores medium.
    # length=11 -> length_score=1, has_digit -> +1,
    # no symbol -> total 2 => would be "medium". The blacklist must force "weak".
    assert strength("Password123") == "weak"
#（注：内容由AI生成）
