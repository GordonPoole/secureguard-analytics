import re
import math
from datetime import datetime

class SecureGuardEngine:
    def __init__(self):
        self.common_weak_sequences = ["123", "abc", "qwerty", "password", "admin"]

    def calculate_shannon_entropy(self, text: str) -> float:
        if not text:
            return 0.0
        frequencies = [float(text.count(char)) / len(text) for char in set(text)]
        entropy = - sum(p * math.log(p, 2) for p in frequencies)
        return round(entropy, 2)

    def analyze(self, secret: str) -> dict:
        length = len(secret)
        has_upper = bool(re.search(r'[A-Z]', secret))
        has_lower = bool(re.search(r'[a-z]', secret))
        has_digit = bool(re.search(r'\d', secret))
        has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>_+-]', secret))
        entropy = self.calculate_shannon_entropy(secret)
        
        score = 0
        score += min(length * 4, 40)
        if has_upper: score += 15
        if has_lower: score += 15
        if has_digit: score += 15
        if has_special: score += 15

        for pattern in self.common_weak_sequences:
            if pattern in secret.lower():
                score -= 30

        score = max(0, min(score, 100))

        if score < 45: 
            rating = "CRITICAL_WEAKNESS"
        elif score < 75: 
            rating = "MODERATE_WARNING"
        else: 
            rating = "STRONG_COMPLIANT"

        return {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "metrics": {
                "character_count": length,
                "has_uppercase": has_upper,
                "has_lowercase": has_lower,
                "has_digits": has_digit,
                "has_special_characters": has_special,
                "shannon_entropy_bits": entropy
            },
            "security_score": score,
            "rating": rating
        }