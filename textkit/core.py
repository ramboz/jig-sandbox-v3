import re


def slugify(text):
    """Lowercase, replace runs of non-alphanumerics with one hyphen, trim hyphens."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9]", "-", text)
    return text.strip("-")


def truncate(text, limit, suffix="..."):
    """Shorten text to at most `limit` characters, ending with `suffix` when cut."""
    if len(text) <= limit:
        return text
    if limit <= len(suffix):
        return suffix[:max(limit, 0)]
    return text[:limit - len(suffix)] + suffix


def word_count(text):
    """Count whitespace-separated words."""
    return len(text.split(" "))


def wrap(text, width):
    """Greedy word wrap; returns a list of lines no longer than `width` where possible."""
    lines, line = [], ""
    for word in text.split():
        candidate = f"{line} {word}".strip()
        if len(candidate) <= width:
            line = candidate
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines
