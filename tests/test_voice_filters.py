import unittest

from voice_filters import filter_voice_lines


class VoiceFilterTest(unittest.TestCase):
    def test_matches_regional_text_and_titles_with_normalized_whitespace(self):
        item = {
            "id": "char_example_CN_001",
            "variants": {
                "en_US": {"text": "Straße\t\n　ＴＥＳＴ"},
                "ja_JP": {"title": "テスト　台詞"},
                "ko_KR": {"title": "표준 제목"},
            },
        }
        items = [item]
        self.assertEqual(filter_voice_lines(items, "  STRASSE   test "), items)
        self.assertEqual(filter_voice_lines(items, "ﾃｽﾄ 台詞"), items)
        self.assertEqual(filter_voice_lines(items, "표준"), items)
        self.assertEqual(filter_voice_lines(items, "test 台詞"), [])

    def test_matches_identifiers_and_unlock_description(self):
        item = {
            "id": "char_example_ITA_CN_002",
            "variants": {
                "en_US": {
                    "source_key": "exact-source-key",
                    "voice_id": "CN_003",
                    "word_key": "recording-set",
                    "lock_description": "Unlock at Trust 50",
                    "text": None,
                }
            },
        }
        for query in (
            "ITA_CN_002",
            "EXACT-SOURCE",
            "ｃｎ＿００３",
            "recording-set",
            "TRUST\u300050",
        ):
            with self.subTest(query=query):
                self.assertEqual(filter_voice_lines([item], query), [item])
        self.assertEqual(filter_voice_lines([item], "None"), [])

    def test_preserves_recording_sets_order_and_identity(self):
        alternate = {
            "id": "char_example_ITA_CN_001",
            "variants": {"en_US": {"title": "Same title"}},
        }
        base = {
            "id": "char_example_CN_001",
            "variants": {"en_US": {"title": "Same title"}},
        }
        items = [alternate, {"id": "other"}, base]
        self.assertIs(filter_voice_lines(items, " \t\u3000"), items)
        filtered = filter_voice_lines(items, "same TITLE")
        self.assertEqual(filtered, [alternate, base])
        self.assertIs(filtered[0], alternate)
        self.assertIs(filtered[1], base)
