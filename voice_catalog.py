"""Build operator voice text separately from the story search index."""

import json
import re
import subprocess
from pathlib import Path

from languages import LANGUAGES
from profile_metadata import profile_records, recording_credits


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key {key!r}")
        result[key] = value
    return result


def read_source_table(root, revision, path):
    try:
        raw = subprocess.check_output(
            ["git", "-C", str(root), "show", f"{revision}:{path}"],
            encoding="utf-8-sig",
        )
        return json.loads(raw, object_pairs_hook=unique_object)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        raise ValueError(f"Cannot read character source table {path}: {exc}") from exc


def build_voice_catalog(root: Path, revision: str, output: Path) -> dict:
    """Write a JSON file for each operator from a checked-out source revision.

    The caller supplies a fresh or empty build directory. Asset keys are source
    metadata and do not establish audio availability or recording language.
    """
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Voice catalog requires a full pinned source SHA")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise ValueError("Voice catalog output must be an empty directory")

    characters = {}
    identities = {}
    counts = {}
    credits = {}
    profiles = {}
    for language, region in LANGUAGES.items():
        path = f"{region}/gamedata/excel/charword_table.json"
        table = read_source_table(root, revision, path)
        credits[language] = recording_credits(table)
        handbook = f"{region}/gamedata/excel/handbook_info_table.json"
        handbook_table = read_source_table(root, revision, handbook)
        profiles[language] = profile_records(handbook_table)
        records = table.get("charWords") if isinstance(table, dict) else None
        if not isinstance(records, dict) or not records:
            raise ValueError(f"Missing or empty charWords in {path}")

        seen = set()
        missing_text = 0
        auxiliary = 0
        for source_key, row in records.items():
            location = f"{path}: charWords[{source_key!r}]"
            if not isinstance(row, dict):
                raise ValueError(f"Invalid voice record in {location}")
            char_id = row.get("charId")
            if isinstance(char_id, str) and re.fullmatch(r"ac_[a-z0-9_]+", char_id):
                auxiliary += 1
                continue
            line_id = row.get("charWordId")
            voice_id = row.get("voiceId")
            index = row.get("voiceIndex")
            if (
                not isinstance(char_id, str)
                or not re.fullmatch(r"char_[a-z0-9_]{1,123}", char_id)
                or not isinstance(line_id, str)
                or not line_id.strip()
                or not isinstance(voice_id, str)
                or not voice_id.strip()
                or type(index) is not int
            ):
                raise ValueError(f"Invalid voice identity in {location}")
            if line_id in seen:
                raise ValueError(f"Duplicate charWordId {line_id!r} in {location}")
            seen.add(line_id)
            identity = (char_id, voice_id)
            if identities.setdefault(line_id, identity) != identity:
                raise ValueError(
                    f"Conflicting voice identity {line_id!r} in {location}"
                )

            voice_text = row.get("voiceText")
            if voice_text is not None and not isinstance(voice_text, str):
                raise ValueError(f"Invalid voice text in {location}")
            if voice_text is None or not voice_text.strip():
                missing_text += 1
                continue
            variants = characters.setdefault(char_id, {}).setdefault(line_id, {})
            variants[language] = {
                "title": row.get("voiceTitle"),
                "text": voice_text,
                "voice_id": voice_id,
                "word_key": row.get("wordKey"),
                "index": index,
                "unlock_type": row.get("unlockType"),
                "unlock_params": row.get("unlockParam"),
                "lock_description": row.get("lockDescription"),
                "source_key": source_key,
                "asset_key": row.get("voiceAsset"),
            }
        usable = len(records) - missing_text - auxiliary
        if not usable:
            raise ValueError(f"No usable voice text in {path}")
        counts[language] = {
            "entries": usable,
            "missing_text": missing_text,
            "auxiliary_entries": auxiliary,
        }

    output.mkdir(parents=True, exist_ok=True)
    character_ids = set(characters)
    for table in profiles.values():
        character_ids.update(table)
    for table in credits.values():
        character_ids.update(table)
    for char_id in sorted(character_ids):
        entries = characters.get(char_id, {})
        items = [
            {"id": line_id, "variants": variants}
            for line_id, variants in entries.items()
        ]
        items.sort(
            key=lambda item: (
                min(variant["index"] for variant in item["variants"].values()),
                item["id"],
            )
        )
        payload = {
            "revision": revision,
            "items": items,
            "profile": {
                lang: rows[char_id]
                for lang, rows in profiles.items()
                if char_id in rows
            },
            "recordings": {
                lang: rows[char_id] for lang, rows in credits.items() if char_id in rows
            },
        }
        (output / f"{char_id}.json").write_text(
            json.dumps(
                payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True
            )
            + "\n",
            encoding="utf-8",
        )
    return {
        "characters": len(character_ids),
        "profiles": {lang: len(rows) for lang, rows in profiles.items()},
        "recordings": {lang: len(rows) for lang, rows in credits.items()},
        "items": sum(len(entries) for entries in characters.values()),
        "languages": counts,
    }
