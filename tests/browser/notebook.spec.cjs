const {test, expect} = require('@playwright/test');

test.beforeEach(async ({page}) => {
  const items = [1, 2].map(ordinal => {
    const path = 'fixture-' + ordinal + '.txt';
    const line = {story:'en_US:' + path, path, ordinal, lang:'en_US', speaker:'A',
      branch:'main', revision:'fixture', source:'fixture', text:'Synthetic ' + ordinal};
    return {...line, variants:{
      en_US: line,
      zh_CN: {...line, story:'zh_CN:' + path, lang:'zh_CN', text:'测试' + ordinal},
    }};
  });
  await page.route('**/api/suggestions?*', r => r.fulfill({json:[]}));
  await page.route('**/api/search?*', r => r.fulfill({json:{total:2,items}}));
  await page.goto('/?ui=en');
  await page.locator('#open-recent').click();
  await page.locator('#keep-history').check();
  await page.locator('#notebook [data-close-dialog]').click();
  await page.locator('#query').fill('Synthetic');
  await page.locator('#submit-search').click();
  await expect(page.locator('.result-card .line-select')).toHaveCount(2);
});

test('copy two selected translations as TSV without source columns', async ({page, context}) => {
  await context.grantPermissions(['clipboard-read', 'clipboard-write']);
  for (const box of await page.locator('.result-card .line-select').all()) await box.check();
  await page.locator('#copy-lines').click();
  const dialog = page.locator('#export-lines');
  await dialog.locator('input[value="zh_CN"]').check();
  await dialog.locator('input[value="en_US"]').check();
  await dialog.locator('input[value="ko_KR"]').uncheck();
  await dialog.locator('input[value="ja_JP"]').uncheck();
  await dialog.locator('#include-source').uncheck();
  await dialog.locator('#copy-confirm').click();
  await expect.poll(() => page.evaluate(() => navigator.clipboard.readText())).toContain('测试2');
  const text = await page.evaluate(() => navigator.clipboard.readText());
  expect(text).not.toContain('fixture-');
  for (const i of [1, 2]) {
    const row = text.split(/\r?\n/).find(line => line.includes('Synthetic ' + i));
    expect(row.split('\t')).toHaveLength(3);
    expect(row.split('\t')).toContain('测试' + i);
  }
});

test('saved lines and recent searches persist independently across navigation', async ({page}) => {
  const save = page.locator('.result-card .line-save').first();
  await save.click();
  await expect(save).toHaveAttribute('aria-pressed','true');
  await page.goto('/?ui=en');
  await page.locator('#open-saved').click();
  const panel = page.locator('#notebook');
  await expect(panel.locator('.saved-line')).toHaveCount(1);
  await panel.locator('.remove-entry').first().click();
  await expect(panel.locator('.saved-line')).toHaveCount(0);
  await page.reload();
  await page.locator('#open-recent').click();
  await panel.locator('.recent-search').first().click();
  await expect(page.locator('.result-card .line-select')).toHaveCount(2);
  await expect(page.locator('#query')).toHaveValue('Synthetic');
  await expect(save).toHaveAttribute('aria-pressed','false');
});

test('favorite restores comparison languages and selection fits narrow screens', async ({page}) => {
  const chinese = page.locator('[data-translation-lang="zh_CN"]');
  await chinese.click();
  await expect(chinese).toHaveAttribute('aria-pressed', 'true');
  await page.locator('.line-save').first().click();
  await page.locator('#all-lines').check();
  await expect(page.locator('#selection-count')).toHaveText('2');
  await page.locator('.line-select').first().uncheck();
  await expect(page.locator('#selection-count')).toHaveText('1');
  await expect(page.locator('#all-lines')).toHaveJSProperty('indeterminate', true);
  for (const selector of ['#selection-bar', '.card-heading', '.search-panel']) {
    const overflow = await page.locator(selector).first().evaluate(node => node.scrollWidth - node.clientWidth);
    expect(overflow).toBeLessThanOrEqual(1);
  }
  await page.locator('#open-saved').click();
  await page.locator('.repeat-search').click();
  await expect(chinese).toHaveAttribute('aria-pressed', 'true');
});

test('distinguishes keyword and speaker history and supports manual copy', async ({page}) => {
  await page.locator('.line-select').first().check();
  await page.locator('#copy-lines').click();
  await page.evaluate(() => Object.defineProperty(navigator, 'clipboard', {value: undefined}));
  await page.locator('#copy-confirm').click();
  await expect(page.locator('#copy-output')).toHaveValue(/fixture-1.txt/);
  await page.locator('#export-lines [data-close-dialog]').click();
  await page.goto('/search?ui=en&speaker=Synthetic');
  await expect(page.locator('.line-select')).toHaveCount(2);
  await page.locator('#open-recent').click();
  const links = page.locator('.recent-search');
  await expect(links).toHaveCount(2);
  expect(new Set(await links.allTextContents()).size).toBe(2);
});
