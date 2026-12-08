import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from languages import LANGUAGES
from voice_catalog import build_voice_catalog


REVISION = "a" * 40


class VoiceCatalogTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.output = self.root / "voices"
        git = patch("voice_catalog.subprocess.check_output", side_effect=self.git_show)
        git.start()
        self.addCleanup(git.stop)

    def git_show(self, args, *, encoding):
        command, source = args[:-1], args[-1]
        self.assertEqual(command, ["git", "-C", str(self.root), "show"])
        revision, source_path = source.split(":", 1)
        self.assertEqual(revision, REVISION)
        return (self.root / source_path).read_text(encoding=encoding)

    def table_path(self, language):
        return self.root / LANGUAGES[language] / "gamedata/excel/charword_table.json"

    def write_table(self, language, entries):
        path = self.table_path(language)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps({"charWords": entries}, ensure_ascii=False), encoding="utf-8"
        )
        path.with_name("handbook_info_table.json").write_text(
            json.dumps({"handbookDict": {}}), encoding="utf-8"
        )

    def row(self, text, *, line_id="shared", char_id="char_012_sample", index=2):
        return {
            "charWordId": line_id,
            "charId": char_id,
            "voiceId": "CN_002",
            "wordKey": char_id,
            "voiceText": text,
            "voiceTitle": "Sample",
            "voiceIndex": index,
            "unlockType": "FAVOR",
            "unlockParam": [{"valueInt": 40}],
            "lockDescription": None,
            "voiceAsset": f"{char_id}/CN_002",
        }

    def set_up_tables(self):
        for language, text in (
            ("ko_KR", " 한국어 "),
            ("zh_CN", "中文"),
            ("ja_JP", "日本語"),
            ("en_US", "English"),
        ):
            self.write_table(language, {f"original_{language}": self.row(text)})

    def test_bundle_keeps_profile_and_cast_by_exact_id_and_region(self):
        self.set_up_tables()
        voice_path = self.table_path("ko_KR")
        voice = json.loads(voice_path.read_text(encoding="utf-8"))
        voice["voiceLangDict"] = {
            "char_012_sample": {
                "charId": "char_012_sample",
                "wordkeys": ["char_012_sample"],
                "dict": {
                    "JP": {
                        "voiceLangType": "JP",
                        "wordkey": "char_012_sample",
                        "cvName": ["Example actor"],
                    },
                },
            },
        }
        voice_path.write_text(json.dumps(voice), encoding="utf-8")
        handbook = {
            "handbookDict": {
                "char_012_sample": {
                    "charID": "char_012_sample",
                    "storyTextAudio": [
                        {
                            "storyTitle": "Profile",
                            "stories": [{"storyText": "Example description"}],
                        },
                    ],
                },
            },
        }
        voice_path.with_name("handbook_info_table.json").write_text(
            json.dumps(handbook), encoding="utf-8"
        )
        build_voice_catalog(self.root, REVISION, self.output)
        record = json.loads(
            (self.output / "char_012_sample.json").read_text(encoding="utf-8")
        )
        self.assertEqual(set(record["recordings"]), {"ko_KR"})
        self.assertEqual(record["recordings"]["ko_KR"][0]["language"], "JP")
        self.assertEqual(set(record["profile"]), {"ko_KR"})
        self.assertEqual(record["profile"]["ko_KR"][0]["title"], "Profile")

    def test_groups_exact_identities_and_preserves_localized_source_data(self):
        self.set_up_tables()
        self.write_table(
            "zh_CN",
            {
                "localized_key": self.row("中文"),
                "cn_only_key": self.row("仅有中文", line_id="cn_only", index=1),
            },
        )
        counts = build_voice_catalog(self.root, REVISION, self.output)
        filename = self.output / "char_012_sample.json"
        payload = json.loads(filename.read_text(encoding="utf-8"))
        self.assertEqual(payload["revision"], REVISION)
        first, shared = payload["items"]
        self.assertEqual(first["id"], "cn_only")
        self.assertEqual(list(first["variants"]), ["zh_CN"])
        self.assertEqual(shared["id"], "shared")
        self.assertEqual(set(shared["variants"]), set(LANGUAGES))
        self.assertEqual(shared["variants"]["ko_KR"]["text"], " 한국어 ")
        self.assertEqual(shared["variants"]["zh_CN"]["source_key"], "localized_key")
        self.assertEqual(shared["variants"]["zh_CN"]["word_key"], "char_012_sample")
        self.assertEqual(
            shared["variants"]["zh_CN"]["asset_key"], "char_012_sample/CN_002"
        )
        self.assertEqual(
            shared["variants"]["zh_CN"]["unlock_params"], [{"valueInt": 40}]
        )
        self.assertEqual(counts["characters"], 1)
        self.assertEqual(counts["items"], 2)
        self.assertEqual(counts["languages"]["zh_CN"]["entries"], 2)
        other_output = self.root / "other"
        build_voice_catalog(self.root, REVISION, other_output)
        self.assertEqual(filename.read_bytes(), (other_output / filename.name).read_bytes())

    def test_keeps_voice_sets_with_the_same_voice_id_separate(self):
        self.set_up_tables()
        alternate = self.row("方言", line_id="char_012_sample_CN_TOPOLECT_CN_002")
        alternate["wordKey"] = "char_012_sample_CN_TOPOLECT"
        self.write_table("zh_CN", {"original": self.row("中文"), "alternate": alternate})
        counts = build_voice_catalog(self.root, REVISION, self.output)
        self.assertEqual(counts["items"], 2)
        payload = json.loads(
            (self.output / "char_012_sample.json").read_text(encoding="utf-8")
        )
        first, second = payload["items"]
        self.assertEqual(first["id"], "char_012_sample_CN_TOPOLECT_CN_002")
        self.assertEqual(second["id"], "shared")
        self.assertEqual(
            first["variants"]["zh_CN"]["voice_id"],
            second["variants"]["zh_CN"]["voice_id"],
        )
        self.assertEqual(
            first["variants"]["zh_CN"]["word_key"], "char_012_sample_CN_TOPOLECT"
        )

    def test_missing_text_remains_missing(self):
        self.set_up_tables()
        self.write_table(
            "en_US",
            {
                "unknown": self.row("English", line_id="separate"),
                "blank": self.row("  "),
            },
        )
        counts = build_voice_catalog(self.root, REVISION, self.output)
        payload = json.loads(
            (self.output / "char_012_sample.json").read_text(encoding="utf-8")
        )
        shared = next(item for item in payload["items"] if item["id"] == "shared")
        self.assertNotIn("en_US", shared["variants"])
        self.assertEqual(counts["languages"]["en_US"]["missing_text"], 1)

    def test_reports_auxiliary_records_without_creating_operator_files(self):
        self.set_up_tables()
        self.write_table(
            "zh_CN",
            {
                "operator": self.row("中文"),
                "event": self.row("活动", line_id="event_only", char_id="ac_example"),
            },
        )
        counts = build_voice_catalog(self.root, REVISION, self.output)
        self.assertEqual(counts["languages"]["zh_CN"]["auxiliary_entries"], 1)
        self.assertEqual(counts["languages"]["zh_CN"]["entries"], 1)
        self.assertFalse((self.output / "ac_example.json").exists())

    def test_rejects_unsafe_output_names_before_writing(self):
        self.set_up_tables()
        self.write_table(
            "en_US", {"bad_path": self.row("English", char_id="../outside")}
        )
        with self.assertRaisesRegex(ValueError, "Invalid voice identity.*bad_path"):
            build_voice_catalog(self.root, REVISION, self.output)
        self.assertFalse(self.output.exists())

    def test_rejects_duplicate_entry_identity(self):
        self.set_up_tables()
        self.write_table(
            "en_US", {"line_one": self.row("First"), "line_two": self.row("Second")}
        )
        with self.assertRaisesRegex(ValueError, "Duplicate charWordId.*line_two"):
            build_voice_catalog(self.root, REVISION, self.output)

    def test_rejects_duplicate_json_key(self):
        self.set_up_tables()
        self.table_path("en_US").write_text(
            '{"charWords":{"duplicate":{},"duplicate":{}}}', encoding="utf-8"
        )
        with self.assertRaisesRegex(ValueError, "Duplicate JSON key 'duplicate'"):
            build_voice_catalog(self.root, REVISION, self.output)

    def test_rejects_conflicting_locale_identity(self):
        self.set_up_tables()
        row = self.row("English")
        row["voiceId"] = "CN_999"
        self.write_table("en_US", {"mismatch": row})
        with self.assertRaisesRegex(
            ValueError, "Conflicting voice identity.*mismatch"
        ):
            build_voice_catalog(self.root, REVISION, self.output)


if __name__ == "__main__":
    unittest.main()
