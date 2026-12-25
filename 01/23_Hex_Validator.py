import re


def is_valid_hex(s: str) -> bool:
    return re.fullmatch(r"#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3}", s) is not None
