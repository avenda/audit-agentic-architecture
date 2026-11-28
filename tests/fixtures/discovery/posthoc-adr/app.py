def interpret(message: str) -> str:
    return "CLOSE" if "out" in message.lower() else "HOLD"
