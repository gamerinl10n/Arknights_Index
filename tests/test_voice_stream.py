import json
import unittest

from voice_media import VoiceMedia


ORIGIN = "https://voice-fixture.example"
REVISION = "a" * 40
CHARACTER = "char_102_texas"
LINE = "char_102_texas_CN_001"


def manifest(path="clips/test.wav"):
    return json.dumps(
        {
            "revision": REVISION,
            "characters": {CHARACTER: {LINE: {"JP": path}}},
        }
    )


class VoiceStreamTest(unittest.TestCase):
    def test_exact_mapping_and_revision(self):
        media = VoiceMedia(None, stream_origin=ORIGIN, stream_manifest=manifest())
        self.assertEqual(media.stream_origin, ORIGIN)
        self.assertEqual(media.for_character(CHARACTER, REVISION), {LINE: {"JP": "clips/test.wav"}})
        self.assertEqual(media.for_character(CHARACTER, "b" * 40), {})
        self.assertEqual(media.files, {})

    def test_manifest_cannot_choose_a_different_origin_or_escape_a_path(self):
        for path in (
            "//other.example/a.wav",
            "https://other.example/a.wav",
            "../a.wav",
            "clips/%2e%2e/a.wav",
            "clips/a.wav?token=secret",
            "clips/a.wav#fragment",
        ):
            with self.subTest(path=path), self.assertRaises(ValueError):
                VoiceMedia(None, stream_origin=ORIGIN, stream_manifest=manifest(path))

    def test_origin_must_be_one_https_hostname_and_both_settings_required(self):
        for origin in (
            "http://voice-fixture.example",
            "https://voice-fixture.example/path",
            "https://user@voice-fixture.example",
            "https://voice-fixture.example;https://other.example",
        ):
            with self.subTest(origin=origin), self.assertRaises(ValueError):
                VoiceMedia(None, stream_origin=origin, stream_manifest=manifest())
        with self.assertRaises(ValueError):
            VoiceMedia(None, stream_origin=ORIGIN)
        with self.assertRaises(ValueError):
            VoiceMedia(None, stream_manifest=manifest())
        with self.assertRaises(ValueError):
            VoiceMedia(".", stream_origin=ORIGIN, stream_manifest=manifest())
