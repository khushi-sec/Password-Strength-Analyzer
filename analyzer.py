import re

COMMON_PASSWORDS = {
    "123456", "password", "123456789", "admin",
    "qwerty", "abc123", "welcome", "password123"
}

def analyze_password(password):
    score = 0
    checks = []
    feedback = []

    # Length
    if len(password) >= 8:
        score += 1
        checks.append("Good length")
    else:
        feedback.append("Use at least 8 characters")

    if len(password) >= 12:
        score += 1
        checks.append("Excellent length")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
        checks.append("Has uppercase")
    else:
        feedback.append("Add uppercase letters")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
        checks.append("Has lowercase")
    else:
        feedback.append("Add lowercase letters")

    # Digits
    if re.search(r"\d", password):
        score += 1
        checks.append("Has numbers")
    else:
        feedback.append("Add numbers")

    # Special chars
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
        checks.append("Has special characters")
    else:
        feedback.append("Add special characters")

    # Common password check
    if password.lower() in COMMON_PASSWORDS:
        feedback.append("Avoid common passwords")
    else:
        score += 1
        checks.append("Not common password")

    # Strength level
    if score <= 2:
        strength = "Weak"
    elif score <= 5:
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "score": score,
        "strength": strength,
        "checks": checks,
        "feedback": feedback
    }