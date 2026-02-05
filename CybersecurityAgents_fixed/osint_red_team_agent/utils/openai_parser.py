import json

ALLOWED_TYPES = {
    "social_profiles": "social_profile",
    "professional_presence": "professional_presence",
    "public_mentions": "public_mention"
}

def parse_openai_osint(raw_text: str, subject: str):
    findings = []

    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError:
        return findings

    for section, finding_type in ALLOWED_TYPES.items():
        items = data.get(section, [])
        if not isinstance(items, list):
            continue

        for item in items:
            if not isinstance(item, dict):
                continue

            findings.append({
                "type": finding_type,
                "subject": subject,
                "data": item,
                "source": "openai",
                "confidence": 0.5
            })

    return findings
