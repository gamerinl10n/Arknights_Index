const {test, expect} = require('@playwright/test');
const {execFileSync} = require('node:child_process');

const origin = 'https://voice-fixture.example';
const clip = origin + '/clips/test.wav';
const path = '/characters/char_102_texas/voice?ui=ko';

function syntheticWav(samples = 8000) {
  const wav = Buffer.alloc(44 + samples * 2);
  wav.write('RIFF', 0);
  wav.writeUInt32LE(wav.length - 8, 4);
  wav.write('WAVEfmt ', 8);
  wav.writeUInt32LE(16, 16);
  wav.writeUInt16LE(1, 20);
  wav.writeUInt16LE(1, 22);
  const sampleRate = 8000;
  wav.writeUInt32LE(sampleRate, 24);
  wav.writeUInt32LE(sampleRate * 2, 28);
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

test('compares local recordings without uploading audio', async ({page}) => {
  const writes = [];
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  page.on('request', request => {
    if (/^https?:/.test(request.url()) && /^(POST|PUT|PATCH)$/.test(request.method())) {
      writes.push(request.url());
    }
  });
  await page.goto(path);
  const first = page.locator('[data-voice-id="char_102_texas_CN_001"]');
  const second = page.locator('[data-voice-id="char_102_texas_CN_002"]');
  const panel = page.locator('#local-voice-panel');
  const audio = panel.locator('audio');
  const choose = async (line, files) => {
    const pending = page.waitForEvent('filechooser');
    await line.locator('[data-local-audio-open]').click();
    await (await pending).setFiles(files);
  };
  const file = (name, samples) => ({name, mimeType: 'audio/wav', buffer: syntheticWav(samples)});
  const verifyPlayback = async duration => {
    await expect(audio).toHaveAttribute('src', /^blob:/);
    await audio.evaluate(el => { el.muted = true; return el.play(); });
    await expect.poll(() => audio.evaluate(el => el.currentTime)).toBeGreaterThan(0.05);
    expect(await audio.evaluate(el => el.duration)).toBeCloseTo(duration, 2);
  };

  await expect(page.locator('#local-voice-files')).toHaveAttribute('multiple', '');
  await expect(audio).toHaveCount(0);
  await choose(first, [file('japanese.wav', 8000), file('korean.wav', 16000)]);
  await expect(first.locator('#local-voice-panel')).toBeVisible();
  await verifyPlayback(1);
  await panel.locator('select').selectOption({label: 'korean.wav'});
  await verifyPlayback(2);

  await choose(second, [file('another.wav', 12000)]);
  await expect(first.locator('#local-voice-panel')).toHaveCount(0);
  await expect(second.locator('#local-voice-panel')).toBeVisible();
  await verifyPlayback(1.5);
  await panel.locator('[data-local-audio-clear]').click();
  await expect(panel).toBeHidden();
  await expect(audio).toHaveCount(0);
  await expect(second.locator('[data-local-audio-open]')).toBeFocused();
  expect(writes).toEqual([]);
  expect(errors).toEqual([]);
});
