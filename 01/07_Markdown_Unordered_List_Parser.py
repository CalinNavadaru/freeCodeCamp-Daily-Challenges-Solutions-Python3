import re


def parse_unordered_list(markdown: str) -> str:
    result = re.findall(r"-\s+(.+)\n?", markdown)
    if result:
        r = ["<ul>"]
        for value in result:
            r.append(f"<li>{value}</li>")
        r.append("</ul>")
        return "".join(r)
    return ""
