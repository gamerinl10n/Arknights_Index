import json
from pathlib import Path
import tempfile
import unittest

from voice_inventory import audit
from voice_media import VoiceMedia


REVISION = "a" * 40
CHARACTER = "char_102_texas"


class VoiceInventoryTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.catalogue = self.root / "catalogue"
        self.catalogue.mkdir()
        self.media = self.root / "media"
        self.media.mkdir()
        self.payload = {
            "revision": REVISION,
            "items": [
                {"id": "base", "variants": {"ko_KR": {"word_key": CHARACTER}}},
                {"id": "alt", "variants": {"ko_KR": {"word_key": "alternate"}}},
                {"id": "unknown", "variants": {"ko_KR": {"word_key": "absent"}}},
            ],
            "recordings": {
                "ko_KR": [
                    {"word_key": CHARACTER, "language": "JP"},
                    {"word_key": CHARACTER, "language": "KR"},
                    {"word_key": "alternate", "language": "ITA"},
                ],
                "en_US": [{"word_key": "absent", "language": "EN"}],
            },
        }
        self.write_catalogue()
        (self.media / "present.mp3").touch()

    def write_catalogue(self, character=CHARACTER):
        (self.catalogue / f"{character}.json").write_text(
            json.dumps(self.payload), encoding="utf-8"
        )

    def media_index(self, revision=REVISION):
        (self.media / "manifest.json").write_text(
            json.dumps(
                {
                    "revision": revision,
                    "characters": {
                        CHARACTER: {
                            "base": {"JP": "present.mp3", "KR": "missing.mp3"},
                            "unknown": {"EN": "present.mp3"},
                        }
                    },
                }
            ),
            encoding="utf-8",
        )
        return VoiceMedia(self.media)

    def test_exact_locale_and_set_join_with_distinct_file_states(self):
        report = audit(self.catalogue, self.media_index(), details=True)
        self.assertEqual(report["lines_without_matching_credit"], 1)
        self.assertEqual(report["expected_recordings"], 3)
        self.assertEqual(
            report["counts"],
            {"file_present": 1, "missing_file": 1, "unregistered": 1},
        )
        self.assertEqual(report["unmatched_keys"], [(CHARACTER, "unknown", "EN")])
        self.assertEqual(report["by_recording"]["ITA"]["unregistered"], 1)

    def test_stale_and_ambiguous_mappings_are_not_counted_as_present(self):
        self.payload["items"][0]["variants"]["en_US"] = {"word_key": "another"}
        self.payload["recordings"]["en_US"].append(
            {"word_key": "another", "language": "JP"}
        )
        self.write_catalogue()
        report = audit(self.catalogue, self.media_index("b" * 40))
        self.assertEqual(
            report["counts"],
            {"stale_revision": 1, "ambiguous_set": 1, "unregistered": 1},
        )

    def test_mixed_catalogue_revisions_are_rejected(self):
        self.payload["revision"] = "b" * 40
        self.write_catalogue("char_103_angel")
        with self.assertRaisesRegex(ValueError, "Mixed catalogue revisions"):
            audit(self.catalogue, VoiceMedia(None))
