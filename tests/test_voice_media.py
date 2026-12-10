import json
from pathlib import Path
import tempfile
import unittest
from urllib.parse import unquote
import wave

from app import create_app
from voice_media import archive_url, prts_url


REVISION = "a" * 40
CHARACTER = "char_012_sample"
BASE_LINE = f"{CHARACTER}_CN_001"
ALT_LINE = f"{CHARACTER}_ITA_CN_001"
MEDIA_NAME = "sample-jp.wav"
PAGE = f"/characters/{CHARACTER}/voice?ui=ko"
MEDIA_URL = f"/voice-media/{MEDIA_NAME}"


class VoiceMediaTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.voices = self.root / "voices"
        self.media = self.root / "media"
        self.voices.mkdir()
        self.media.mkdir()
        (self.voices / f"{CHARACTER}.json").write_text(
            json.dumps(
                {
                    "revision": REVISION,
                    "items": [
                        {
                            "id": line,
                            "variants": {
                                "ko_KR": {
                                    "title": title,
                                    "text": "Synthetic test line",
                                    "source_key": line,
                                    "word_key": word_key,
                                    "voice_id": "CN_001",
                                    "lock_description": None,
                                }
                            },
                        }
                        for line, title, word_key in (
                            (BASE_LINE, "Sample base", CHARACTER),
                            (ALT_LINE, "Sample alternate", f"{CHARACTER}_ITA"),
                        )
                    ],
                }
            ),
            encoding="utf-8",
        )
        with wave.open(str(self.media / MEDIA_NAME), "wb") as recording:
            recording.setparams((1, 2, 8000, 0, "NONE", "not compressed"))
            recording.writeframes(bytes(800))
        (self.media / "unlisted.wav").write_bytes(
            (self.media / MEDIA_NAME).read_bytes()
        )

    def client(self, revision=REVISION):
        (self.media / "manifest.json").write_text(
            json.dumps(
                {
                    "revision": revision,
                    "characters": {CHARACTER: {BASE_LINE: {"JP": MEDIA_NAME}}},
                }
            ),
            encoding="utf-8",
        )
        return create_app(
            database=str(self.root / "missing.sqlite"),
            readonly=True,
            voice_root=self.voices,
            voice_media_root=self.media,
        ).test_client()

    def test_prts_pages_use_a_verified_exact_character_id(self):
        examples = {
            "char_285_medic2": "Lancet-2",
            "char_291_aglina": "安洁莉娜",
            "char_002_amiya": "阿米娅",
            "char_1001_amiya2": "阿米娅(近卫)",
            "char_1037_amiya3": "阿米娅(医疗)",
        }
        for character, title in examples.items():
            with self.subTest(character=character):
                self.assertEqual(
                    unquote(prts_url(character)), f"https://prts.wiki/w/{title}/语音记录"
                )
        self.assertIsNone(prts_url("char_002_amiya_ITA"))
        self.assertIsNone(prts_url("unknown"))

    def test_exact_line_has_audio_but_alternate_does_not(self):
        client = self.client()
        base = client.get(PAGE + "&voice_q=Sample+base")
        self.assertEqual(base.status_code, 200)
        self.assertIn("<audio", base.text)
        self.assertIn('preload="none"', base.text)
        self.assertIn("일본어", base.text)
        self.assertIn(MEDIA_URL, base.text)
        alternate = client.get(PAGE + "&voice_q=Sample+alternate")
        self.assertEqual(alternate.status_code, 200)
        self.assertIn("Sample alternate", alternate.text)
        self.assertNotIn("<audio", alternate.text)

    def test_media_range_and_manifest_allowlist(self):
        client = self.client()
        with client.get(MEDIA_URL, headers={"Range": "bytes=0-3"}) as response:
            self.assertEqual(response.status_code, 206)
            self.assertEqual(response.data, b"RIFF")
            self.assertEqual(response.headers["Accept-Ranges"], "bytes")
        self.assertEqual(client.get("/voice-media/unlisted.wav").status_code, 404)
        self.assertEqual(client.get("/voice-media/manifest.json").status_code, 404)

    def test_stale_manifest_keeps_text_without_audio(self):
        response = self.client(revision="b" * 40).get(PAGE)
        self.assertEqual(response.status_code, 200)
        self.assertIn("Sample base", response.text)
        self.assertNotIn("<audio", response.text)

    def test_archive_requires_known_exact_character_id(self):
        self.assertEqual(
            archive_url("char_102_texas"),
            "https://pseudomon.github.io/tlvr/operators/texas",
        )
        self.assertEqual(
            archive_url("char_1028_texas2"),
            "https://pseudomon.github.io/tlvr/operators/texas2",
        )
        self.assertIsNone(archive_url("char_9999_texas"))
        self.assertIsNone(archive_url("char_102_texas_ita"))
