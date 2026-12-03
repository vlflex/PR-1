def word_count(text: str) -> int:
    return len(text.split())


def char_count(text: str) -> int:
    return len(text)

def is_empty(text):
    return not text.strip()