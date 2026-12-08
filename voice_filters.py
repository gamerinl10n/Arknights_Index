"""Filter a character's voice records by their original multilingual fields."""

from unicodedata import normalize


SEARCH_FIELDS = (
    "title",
    "text",
    "source_key",
    "voice_id",
    "word_key",
    "lock_description",
)


def search_text(value):
    if not isinstance(value, str):
        return ""
    return " ".join(normalize("NFKC", value).casefold().split())


def matches_voice_line(item, phrase):
    if phrase in search_text(item.get("id")):
        return True
    return any(
        phrase in search_text(variant.get(field))
        for variant in item.get("variants", {}).values()
        for field in SEARCH_FIELDS
    )


def filter_voice_lines(items, query):
    """Return matching entries in source order without merging recording sets."""
    phrase = search_text(query)
    if not phrase:
        return items
    return [item for item in items if matches_voice_line(item, phrase)]
