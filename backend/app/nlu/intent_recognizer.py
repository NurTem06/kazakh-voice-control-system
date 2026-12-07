
import re

from .normalizer import normalize_text
from .rules import INTENT_RULES, SEARCH_PATTERNS


def recognize_intent(text: str) -> tuple[str, dict]:

    normalized = normalize_text(text)

    if not normalized:
        return "UNKNOWN", {}

    # Recognize fixed command phrases
    for intent, phrases in INTENT_RULES.items():

        if normalized in phrases:
            return intent, {}

    # Recognize search commands
    for pattern in SEARCH_PATTERNS:

        match = re.fullmatch(
            pattern,
            text.strip(),
            flags=re.IGNORECASE
        )

        if match:
            query = match.group("query").strip()

            if query:
                return "web_search", {
                    "query": query
                }

    # Reject unsupported commands
    return "UNKNOWN", {}
