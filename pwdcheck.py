"""A small password strength checker with a local common-password blacklist."""


def length_score(password: str) -> int:
    """Return 0..2 based on length."""
    n = len(password)
    if n < 8:
        return 0
    if n < 12:
        return 1
    return 2


def has_digit(password: str) -> bool:
    return any(ch.isdigit() for ch in password)


def has_symbol(password: str) -> bool:
    symbols = "!@#$%^&*()-_=+[]{};:,.?/"
    return any(ch in symbols for ch in password)


# A small local static blacklist of extremely common weak passwords.
# Comparison is case-insensitive (see is_common_password).
COMMON_PASSWORDS = frozenset(
    {
        "password",
        "password1",
        "password123",
        "123456",
        "12345678",
        "123456789",
        "qwerty",
        "abc123",
        "iloveyou",
        "admin",
        "letmein",
        "welcome",
    }
)


def is_common_password(password: str) -> bool:
    """Return True if the password case-insensitively matches the local blacklist."""
    return password.lower() in COMMON_PASSWORDS


def strength(password: str) -> str:
    """Return 'weak', 'medium' or 'strong'.

    A password that hits the common-password blacklist is always downgraded
    to 'weak', regardless of length / digit / symbol score.
    """
    if is_common_password(password):
        return "weak"
    score = length_score(password)
    if has_digit(password):
        score += 1
    if has_symbol(password):
        score += 1
    if score <= 1:
        return "weak"
    if score <= 3:
        return "medium"
    return "strong"
#（注：内容由AI生成）
