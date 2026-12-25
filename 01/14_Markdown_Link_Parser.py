import re

def parse_link(markdown: str) -> str:

    match = re.match(r"\[(.+)]\((.+)\)", markdown)
    if match:
        return f"<a href=\"{match.group(2)}\">{match.group(1)}</a>"
    return ""