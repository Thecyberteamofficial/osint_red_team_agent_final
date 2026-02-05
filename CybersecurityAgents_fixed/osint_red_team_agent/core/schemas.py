# schemas.py
OSINT_FINDING_SCHEMA = {
    "type": "object",
    "properties": {
        "type": {"type": "string"},
        "subject": {"type": "string"},
        "platform": {"type": "string"},
        "handle": {"type": "string"},
        "source": {"type": "string"},
        "confidence": {"type": "number", "minimum": 0, "maximum": 1}
    },
    "required": ["type", "subject", "platform", "handle", "source", "confidence"]
}
