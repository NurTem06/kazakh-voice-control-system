
import re
import unicodedata


def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFC", text)

    text = text.casefold()

    text = re.sub(r"\s+", " ", text)

    text = text.strip()

    text = text.strip(".,!?;: ")

    return text
