import re


def password_strength(password):
    """Check password strength (0-100)."""
    score = 0
    if len(password) >= 8: score += 25
    if re.search(r'[a-z]', password): score += 25
    if re.search(r'[A-Z]', password): score += 25
    if re.search(r'[0-9]', password): score += 25
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password): score += 25
    return min(score, 100)