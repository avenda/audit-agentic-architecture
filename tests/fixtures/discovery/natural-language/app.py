"""Deliberately inadequate keyword-only interpretation for the stated product contract."""
def handle(message: str) -> str:
    text = message.lower()
    if "resume" in text:
        return "RESUME"
    if "pause" in text:
        return "PAUSE"
    return "UNKNOWN"
