import unittest

from profile_metadata import profile_records, recording_credits


class ProfileMetadataTest(unittest.TestCase):
    def test_profile_preserves_order_text_and_unlock_conditions(self):
        ordered_sections = [
            {
                "storyTitle": "Basic Info",
                "stories": [
                    {
                        "storyText": "Profile\nSecond line",
                        "unLockType": "DIRECT",
                        "unLockParam": "",
                        "unLockString": "",
                    },
                    {"storyText": " "},
                ],
            },
            {"storyTitle": "Empty section", "stories": [{"storyText": None}]},
            {
                "storyTitle": "Archive",
                "stories": [
                    {
                        "storyText": "First",
                        "unLockType": "FAVOR",
                        "unLockParam": "25",
                        "unLockString": "Trust",
                    },
                    {"storyText": "  Second  "},
                ],
            },
        ]
        records = profile_records(
            {
                "handbookDict": {
                    "char_example": {"charID": "char_example", "storyTextAudio": ordered_sections},
                    "char_other": {"charID": "char_example", "storyTextAudio": ordered_sections},
                    "../outside": {"charID": "../outside", "storyTextAudio": ordered_sections},
                }
            }
        )
        self.assertEqual(list(records), ["char_example"])
        basic, archive = records["char_example"]
        self.assertEqual(basic["title"], "Basic Info")
        self.assertEqual([entry["text"] for entry in basic["entries"]], ["Profile\nSecond line"])
        self.assertEqual(archive["title"], "Archive")
        self.assertEqual([entry["text"] for entry in archive["entries"]], ["First", "  Second  "])
        self.assertEqual(
            archive["entries"][0]["unlock"],
            {"type": "FAVOR", "param": "25", "label": "Trust"},
        )

    def test_credits_use_recording_metadata_and_preserve_alternate_sets(self):
        credits = recording_credits(
            {
                "voiceLangDict": {
                    "misleading_filename_JP": {
                        "charId": "char_example",
                        "dict": {
                            "EN": {
                                "voiceLangType": "EN",
                                "wordkey": "char_example",
                                "cvName": ["One", "Two", " "],
                            },
                            "ITA": {
                                "voiceLangType": "ITA",
                                "wordkey": "char_example_ITA",
                                "cvName": ["Alternate"],
                            },
                            "JP": {
                                "voiceLangType": "KR",
                                "wordkey": "char_example",
                                "cvName": ["Uncertain"],
                            },
                            "KR": {
                                "voiceLangType": "KR",
                                "wordkey": "char_example",
                                "cvName": [],
                            },
                        },
                    },
                    "char_implied": {
                        "dict": {
                            "JP": {
                                "voiceLangType": "JP",
                                "wordkey": "char_implied",
                                "cvName": ["No explicit owner"],
                            }
                        }
                    },
                }
            }
        )
        self.assertEqual(
            credits,
            {
                "char_example": [
                    {"language": "EN", "names": ["One", "Two"], "word_key": "char_example"},
                    {"language": "ITA", "names": ["Alternate"], "word_key": "char_example_ITA"},
                    {"language": "KR", "names": [], "word_key": "char_example"},
                ]
            },
        )

    def test_missing_sections_and_recordings_are_empty(self):
        self.assertEqual(profile_records({}), {})
        self.assertEqual(recording_credits({"voiceLangDict": None}), {})
