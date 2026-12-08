const {test, expect} = require('@playwright/test');
const {execFileSync} = require('node:child_process');

const origin = 'https://voice-fixture.example';
const clip = origin + '/clips/test.wav';
const path = '/characters/char_102_texas/voice?ui=ko';

function syntheticWav() {
  const samples = 8000;
  const wav = Buffer.alloc(44 + samples * 2);
  wav.write('RIFF', 0);
  wav.writeUInt32LE(wav.length - 8, 4);
  wav.write('WAVEfmt ', 8);
  wav.writeUInt32LE(16, 16);
  wav.writeUInt16LE(1, 20);
  wav.writeUInt16LE(1, 22);
  wav.writeUInt32LE(samples, 24);
  wav.writeUInt32LE(samples * 2, 28);
  wav.writeUInt16LE(2, 32);
  wav.writeUInt16LE(16, 34);
  wav.write('data', 36);
  wav.writeUInt32LE(samples * 2, 40);
  return wav;
}

test('decodes a configured external audio fixture in the character view', async ({page}) => {
  const rendered = JSON.parse(execFileSync('python', ['-c', `
import json
import os
from pathlib import Path

catalogue = json.loads(Path("generated/voices/char_102_texas.json").read_text(encoding="utf-8"))
os.environ.pop("ASI_VOICE_MEDIA_ROOT", None)
os.environ["ASI_VOICE_STREAM_ORIGIN"] = "https://voice-fixture.example"
os.environ["ASI_VOICE_STREAM_MANIFEST"] = json.dumps({
    "revision": catalogue["revision"],
    "characters": {"char_102_texas": {"char_102_texas_CN_001": {"JP": "clips/test.wav"}}},
})
from app import app
response = app.test_client().get("/characters/char_102_texas/voice?ui=ko")
assert response.status_code == 200, response.status_code
print(json.dumps({"body": response.text, "csp": response.headers["Content-Security-Policy"]}))
`], {encoding: 'utf8'}));
  expect(rendered.csp).toContain("media-src 'self' " + origin);

  await page.route(url => url.pathname + url.search === path, route => route.fulfill({
    contentType: 'text/html; charset=utf-8',
    headers: {'content-security-policy': rendered.csp},
    body: rendered.body,
  }));
  await page.route(clip, route => route.fulfill({
    contentType: 'audio/wav',
    body: syntheticWav(),
  }));
  await page.goto(path);
  const audio = page.locator('[data-voice-id="char_102_texas_CN_001"] audio');
  await expect(page.locator('audio')).toHaveCount(1);
  await expect(audio).toHaveAttribute('src', clip);
  await expect(audio).toHaveAttribute('preload', 'none');
  await audio.evaluate(el => { el.muted = true; return el.play(); });
  await expect.poll(() => audio.evaluate(el => el.currentTime)).toBeGreaterThan(0.1);
  expect(await audio.evaluate(el => el.duration)).toBeCloseTo(1);
});
