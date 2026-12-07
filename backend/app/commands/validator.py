
from .registry import COMMAND_REGISTRY


def validate_command(intent, params):
    if intent not in COMMAND_REGISTRY:
        return False

    if not isinstance(params, dict):
        return False

    if intent == "web_search":
        if set(params) != {"query"}:
            return False

        query = params["query"]

        if not isinstance(query, str):
            return False

        if not query.strip() or len(query) > 200:
            return False

        return True

    return not params
