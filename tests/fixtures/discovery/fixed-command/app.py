"""A tiny local command vocabulary: no LLM contract or natural language promise."""
VALID = {"pause", "resume"}

def handle(command: str) -> str:
    command = command.strip().lower()
    if command not in VALID:
        return "INVALID_COMMAND"
    return "PAUSED" if command == "pause" else "RUNNING"
