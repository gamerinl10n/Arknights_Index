const {test, expect} = require('@playwright/test');

test('opens a character voice reference from an existing search', async ({page}) => {
  const parameters = new URLSearchParams({ui: 'ko', lang: 'ko_KR', speaker: '텍사스'});
  await page.goto('/?' + parameters);
  const entry = page.getByRole('link', {name: '텍사스 음성 대사'});
  await expect(entry).toBeVisible();
  await entry.click();
  await expect(page).toHaveURL(/\/characters\/char_102_texas\/voice\?ui=ko$/);
  await expect(page.getByRole('heading', {name: '텍사스 · 캐릭터 음성 대사'})).toBeVisible();
  const record = page.locator('.voice-records > li').filter({
    has: page.getByRole('heading', {name: '어시스턴트 임명', exact: true}),
  });
  await expect(record).toHaveCount(1);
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
