"""Audit local voice media against exact catalogue and recording-set keys."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

from voice_media import VoiceMedia


def audit(voice_root, media, *, details=False):
    revision = None
    characters = 0
    lines = 0
    lines_without_matching_credit = 0
    expected = defaultdict(set)
    files = sorted(Path(voice_root).glob("char_*.json"))
    if not files:
        raise ValueError("Voice catalogue contains no character files")

    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        source = data["revision"]
        if not isinstance(source, str) or not re.fullmatch(r"[0-9a-f]{40}", source):
            raise ValueError(f"Invalid catalogue revision: {path.name}")
        if revision is None:
            revision = source
        elif source != revision:
            raise ValueError(f"Mixed catalogue revisions: {path.name}")
        characters += 1

        credits = defaultdict(set)
        for locale, recordings in data["recordings"].items():
            for recording in recordings:
                credits[(locale, recording["word_key"])].add(recording["language"])

        for item in data["items"]:
            lines += 1
            matched = False
            for locale, variant in item["variants"].items():
                word_key = variant.get("word_key")
                for recording in credits[(locale, word_key)]:
                    expected[(path.stem, item["id"], recording)].add(word_key)
                    matched = True
            lines_without_matching_credit += not matched

    stale = media.revision is not None and media.revision != revision
    counts = Counter()
    by_recording = defaultdict(Counter)
    rows = []
    for key in sorted(expected):
        character, line, recording = key
        filename = media.registered.get(key)
        if len(expected[key]) > 1:
            status = "ambiguous_set"
        elif not filename:
            status = "unregistered"
        elif stale:
            status = "stale_revision"
        elif media.stream_origin:
            status = "stream_configured"
        elif filename not in media.files:
            status = "missing_file"
        else:
            status = "file_present"
        counts[status] += 1
        by_recording[recording][status] += 1
        if details:
            rows.append(
                {
                    "character": character,
                    "line": line,
                    "recording": recording,
                    "word_keys": sorted(expected[key]),
                    "status": status,
                }
            )

    unmatched = sorted(media.registered.keys() - expected.keys())
    report = {
        "catalogue_revision": revision,
        "media_revision": media.revision,
        "characters": characters,
        "lines": lines,
        "lines_without_matching_credit": lines_without_matching_credit,
        "expected_recordings": len(expected),
        "unmatched_registrations": len(unmatched),
        "counts": dict(counts),
        "by_recording": dict(by_recording),
    }
    if details:
        report["entries"] = rows
        report["unmatched_keys"] = unmatched
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--voice-root", type=Path, default=Path("generated/voices"))
    parser.add_argument("--media-root", type=Path)
    parser.add_argument("--stream-origin")
    parser.add_argument("--stream-manifest", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        manifest = (
            args.stream_manifest.read_text(encoding="utf-8")
            if args.stream_manifest is not None
            else None
        )
        media = VoiceMedia(
            args.media_root,
            stream_origin=args.stream_origin,
            stream_manifest=manifest,
        )
        report = audit(args.voice_root, media, details=args.details)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"Voice inventory failed: {error}\n")
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
