"""Extract profile text and explicit recording credits from one source region."""

import re


CHARACTER_ID = re.compile(r"char_[a-z0-9_]{1,123}")


def profile_records(handbook_table: dict) -> dict:
    """Keep each profile section and condition in its original source order."""
    profiles = {}
    for key, handbook in (handbook_table.get("handbookDict") or {}).items():
        if not CHARACTER_ID.fullmatch(key) or handbook.get("charID") != key:
            continue

        sections = []
        for section in handbook.get("storyTextAudio") or []:
            entries = []
            for story in section.get("stories") or []:
                text = story.get("storyText")
                if not isinstance(text, str) or not text.strip():
                    continue
                entries.append(
                    {
                        "text": text,
                        "unlock": {
                            "type": story.get("unLockType"),
                            "param": story.get("unLockParam"),
                            "label": story.get("unLockString"),
                        },
                    }
                )
            if entries:
                sections.append(
                    {"title": section.get("storyTitle") or "", "entries": entries}
                )
        if sections:
            profiles[key] = sections
    return profiles


def recording_credits(voice_table: dict) -> dict:
    """Use the set and language declared in the recording dictionary."""
    credits = {}
    for owner in (voice_table.get("voiceLangDict") or {}).values():
        char_id = owner.get("charId")
        if not isinstance(char_id, str) or not CHARACTER_ID.fullmatch(char_id):
            continue

        for language, recording in (owner.get("dict") or {}).items():
            word_key = recording.get("wordkey")
            if (
                not language.strip()
                or recording.get("voiceLangType") != language
                or not isinstance(word_key, str)
                or not word_key.strip()
            ):
                continue
            names = [
                name
                for name in recording.get("cvName") or []
                if isinstance(name, str) and name.strip()
            ]
            credits.setdefault(char_id, []).append(
                {"language": language, "names": names, "word_key": word_key}
            )
    return credits
