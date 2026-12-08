const {test, expect} = require('@playwright/test');

test('opens a character voice reference from an existing search', async ({page}) => {
  const parameters = new URLSearchParams({ui: 'ko', lang: 'ko_KR', speaker: '텍사스'});
  await page.goto('/?' + parameters);
  const entry = page.getByRole('link', {name: '텍사스 인물 자료'});
  await expect(entry).toBeVisible();
  await entry.click();
  await expect(page).toHaveURL(/\/characters\/char_102_texas\/voice\?ui=ko$/);
  await expect(page.getByRole('heading', {name: '텍사스 · 인물 자료'})).toBeVisible();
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
