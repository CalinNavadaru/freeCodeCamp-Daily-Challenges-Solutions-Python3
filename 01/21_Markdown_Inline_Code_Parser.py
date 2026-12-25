import re


def parse_inline_code(markdown: str) -> str:
    return re.subn(r"`([^`]+)`", r"<code>\1</code>", markdown)[0]
