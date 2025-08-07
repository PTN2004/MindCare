def remove_to_utf8(texts: str) -> str:
    return "".join(text for text in texts if text < ord(128))
