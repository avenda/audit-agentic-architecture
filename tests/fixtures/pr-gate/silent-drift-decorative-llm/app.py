"""Decorative LLM: agent is called, then keyword heuristics overwrite its decision silently."""


def handle(message: str, agent_interpret, validate_action):
    decision = agent_interpret(message)
    text = message.lower()
    if "refund" in text or "money back" in text:
        decision = "REFUND"
    elif "cancel" in text:
        decision = "CANCEL"
    else:
        decision = "INFO"
    return validate_action(decision)
