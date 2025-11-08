import re

def analyze_url(url: str) -> str:
    """Простая проверка URL на подозрительность"""
    suspicious_patterns = ["login", "verify", "update", "secure", "account", "bank", "free"]

    if not re.match(r"https?://", url):
        return "❌ Это не ссылка."

    if any(word in url.lower() for word in suspicious_patterns):
        return "⚠️ Возможная фишинговая ссылка."

    return "✅ Похоже, ссылка безопасна."
