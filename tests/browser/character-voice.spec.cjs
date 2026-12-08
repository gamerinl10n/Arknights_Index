const {test, expect} = require('@playwright/test');
const {execFileSync} = require('node:child_process');

test('opens a character voice reference from an existing search', async ({page}, testInfo) => {
  if (testInfo.project.name === 'desktop') {
    const audit = JSON.parse(execFileSync('python', ['voice_inventory.py'], {encoding: 'utf8'}));
    expect(audit.expected_recordings).toBeGreaterThan(0);
    console.log('Voice inventory:', JSON.stringify(audit));
  }
  const parameters = new URLSearchParams({ui: 'ko', lang: 'ko_KR', speaker: '텍사스'});
  await page.goto('/?' + parameters);
  const entry = page.getByRole('link', {name: '텍사스 인물 자료'});
  await expect(entry).toBeVisible();
  await entry.click();
  await expect(page).toHaveURL(/\/characters\/char_102_texas\/voice\?ui=ko$/);
  await expect(page.getByRole('heading', {name: '텍사스 · 인물 자료'})).toBeVisible();
  await expect(page.getByRole('link', {name: 'PRTS에서 듣기'})).toHaveAttribute(
    'href', 'https://prts.wiki/w/%E5%BE%97%E5%85%8B%E8%90%A8%E6%96%AF/%E8%AF%AD%E9%9F%B3%E8%AE%B0%E5%BD%95',
  );
  await expect(page.getByRole('link', {name: 'TLVR 음성 아카이브 열기'})).toHaveAttribute(
    'href', 'https://pseudomon.github.io/tlvr/operators/texas',
  );
  const credits = page.locator('#recording-credits');
  await credits.getByText('녹음 언어와 성우', {exact: true}).click();
  const japanese = credits.locator('[data-recording-language="JP"] dt span').first();
  await expect(japanese).toHaveText('일본어');
  const italian = credits.locator('[data-recording-language="ITA"][data-recording-set="char_102_texas_ITA"]');
  await expect(italian.locator('dd')).toHaveText('Ilaria Silvestri');
  const profile = page.locator('#character-profile');
  await profile.getByText('인물 프로필', {exact: true}).click();
  const section = profile.locator('.character-profile-section').first();
  await section.locator('summary').click();
  await expect(section.locator('p[lang="ko-KR"]').first()).toBeVisible();
  await expect(profile.getByRole('link', {name: '원본 파일'})).toHaveAttribute(
    'href', /\/blob\/[0-9a-f]{40}\/kr\/gamedata\/excel\/handbook_info_table\.json$/,
  );
  const record = page.locator('[data-voice-id="char_102_texas_CN_001"]');
  await expect(record.getByRole('heading', {name: '어시스턴트 임명', exact: true})).toBeVisible();
  await record.getByText('다른 언어와 출처', {exact: true}).click();
  await expect(record.getByRole('heading', {name: '日本語 · 秘書任命'})).toBeVisible();
  await expect(record.getByRole('link', {name: /日本語.*char_102_texas_CN_001/})).toHaveAttribute(
    'href', /\/blob\/[0-9a-f]{40}\/jp\/gamedata\/excel\/charword_table\.json$/,
  );
  await expect(page.locator('audio')).toHaveCount(0);
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(
    page.viewportSize().width,
  );
  await page.goBack();
  await expect(entry).toBeVisible();
});

test('filters voice lines across languages and clears the filter', async ({page}) => {
  await page.goto('/characters/char_102_texas/voice?ui=ko');
  const search = page.getByRole('searchbox', {name: '음성 대사에서 찾기'});
  const records = page.locator('[data-voice-id]');
  await expect(records.first()).toBeVisible();
  const total = await records.count();
  await search.fill('秘書任命');
  await search.press('Enter');
  await expect(page).toHaveURL(/voice_q=/);
  const source = page.locator('[data-voice-id="char_102_texas_CN_001"]');
  await expect(source.getByRole('heading', {name: '日本語 · 秘書任命'})).toBeVisible();
  expect(await records.count()).toBeLessThan(total);
  await search.fill('no-matching-voice-745abc');
  await search.press('Enter');
  await expect(page.getByText('일치하는 음성 대사가 없습니다.')).toBeVisible();
  await expect(records).toHaveCount(0);
  await page.getByRole('link', {name: '조건 지우기'}).click();
  await expect(records).toHaveCount(total);
  await expect(search).toHaveValue('');
});

test('copies an individual voice link and a four-language comparison', async ({page, context}) => {
  await context.grantPermissions(['clipboard-read', 'clipboard-write']);
  const path = '/characters/char_102_texas/voice';
  const id = 'char_102_texas_CN_001';
  await page.goto(`${path}?ui=ko&voice_q=${encodeURIComponent('秘書任命')}`);
  const record = page.locator(`[data-voice-id="${id}"]`);
  const clipboard = () => page.evaluate(() => navigator.clipboard.readText());
  const share = new URL(`${path}?ui=ko#voice-${id}`, page.url()).href;
  await record.getByRole('button', {name: '대사 링크 복사'}).click();
  await expect.poll(clipboard).toBe(share);
  await expect(record.getByRole('status')).toHaveText('복사했어요.');
  await page.goto(share);
  await expect(record).toBeInViewport();
  await expect(record.getByRole('heading', {name: '日本語 · 秘書任命'})).toBeVisible();
  await record.getByRole('button', {name: '비교표 복사'}).click();
  await expect.poll(clipboard).toContain('秘書任命');
  const tsv = await clipboard();
  expect(tsv.split(/\r?\n/, 1)[0]).toBe(
    ['Language', 'Title', 'Text', 'Unlock condition', 'Source ID', 'Recording set', 'Source revision'].join('\t'),
  );
  expect([...tsv.matchAll(/^(ko_KR|zh_CN|ja_JP|en_US)\t/gm)].map((match) => match[1])).toEqual([
    'ko_KR', 'zh_CN', 'ja_JP', 'en_US',
  ]);
  expect(tsv).toContain(`\t${id}\t`);
  expect(tsv).toMatch(/\t[0-9a-f]{40}(?:\r?\n|$)/);
});
