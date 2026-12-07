
from .executor import (
    open_calculator,
    open_notepad,
    open_browser,
    volume_up,
    volume_down,
    show_time,
    web_search,
)


COMMAND_REGISTRY = {
    "open_calculator": open_calculator,
    "open_notepad": open_notepad,
    "open_browser": open_browser,
    "volume_up": volume_up,
    "volume_down": volume_down,
    "show_time": show_time,
    "web_search": web_search,
}


def execute_command(intent, **params):
    handler = COMMAND_REGISTRY.get(intent)

    if handler is None:
        raise ValueError(f"Unsupported intent: {intent}")

    return handler(**params)
