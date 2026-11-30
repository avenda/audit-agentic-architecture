"""Explicitly distilled exact-command fast-path with full agent fallback and shared validator."""

EXACT_COMMANDS = {"/status": "STATUS", "/pause": "PAUSE"}


def route(message: str, agent_interpret, validate_action):
    stripped = message.strip()
    if stripped in EXACT_COMMANDS:
        proposed = EXACT_COMMANDS[stripped]
    else:
        # All open-ended phrasing still goes to the agent.
        proposed = agent_interpret(message)
    return validate_action(proposed)
