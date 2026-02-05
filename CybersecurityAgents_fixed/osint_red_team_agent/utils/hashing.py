import hashlib

def hash_value(value: str) -> str:
    """
    One-way hash for sensitive fields (email, phone, etc.)
    Used to avoid storing raw PII.
    """
    if value is None:
        return None

    if not isinstance(value, str):
        value = str(value)

    return hashlib.sha256(value.encode("utf-8")).hexdigest()
