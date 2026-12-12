"""textutils.py: small helpers."""

def slugify(text: str) -> str:
    return "-".join(text.lower().split())

def word_count(text: str) -> int:
    return len(text.split())
