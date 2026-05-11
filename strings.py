import re


def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug (lowercase, hyphen-separated)."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    return text


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate text to max_length characters, appending suffix if cut."""
    if len(text) <= max_length:
        return text
    return text[:max_length] + suffix


def camel_to_snake(name: str) -> str:
    """Convert a camelCase or PascalCase name to snake_case."""
    name = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name)
    name = re.sub(r"([a-z\d])([A-Z])", r"\1_\2", name)
    return name.lower()
