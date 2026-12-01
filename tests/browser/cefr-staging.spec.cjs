const { test, expect } = require('@playwright/test');

test('CEFR route stays fail-closed and never exposes provisional words', async ({ page }) => {
  const pageErrors = [];
  page.on('pageerror', error => pageErrors.push(error.message));
  await page.goto('/#cefr-vocabulary');
  await expect(page.locator('#app h1')).toHaveText('CEFR Vocabulary');
  await expect(page.locator('#app')).toContainText('undergoing accuracy and audio checks');
  await expect(page.locator('[data-cefr-card]')).toHaveCount(0);
  await expect(page.getByText('1,000 English words. Five steps forward.')).toHaveCount(0);
  await expect(page.getByRole('link', { name: 'Back to Academy' })).toBeVisible();
  expect(pageErrors).toEqual([]);
});

test('main navigation remains usable at desktop and mobile breakpoints', async ({ page }) => {
  const pageErrors = [];
  page.on('pageerror', error => pageErrors.push(error.message));
  await page.goto('/');
  const nav = page.getByRole('navigation', { name: 'Main navigation' });
  const menu = page.getByRole('button', { name: 'Toggle menu' });
  if (await menu.isVisible()) {
    await menu.click();
    await expect(menu).toHaveAttribute('aria-expanded', 'true');
    await expect(nav).toHaveClass(/open/);
    await nav.getByRole('link', { name: 'Lessons', exact: true }).click();
    await expect(page).toHaveURL(/#courses/);
    await expect(menu).toHaveAttribute('aria-expanded', 'false');
  } else {
    await expect(nav).toBeVisible();
    await expect(nav.getByRole('link', { name: 'Lessons', exact: true })).toBeVisible();
  }
  expect(pageErrors).toEqual([]);
});

test('mobile and desktop layouts have no horizontal page overflow', async ({ page }) => {
  await page.goto('/#cefr-vocabulary');
  const dimensions = await page.evaluate(() => ({
    viewport: document.documentElement.clientWidth,
    document: document.documentElement.scrollWidth,
    body: document.body.scrollWidth
  }));
  expect(dimensions.document).toBeLessThanOrEqual(dimensions.viewport + 1);
  expect(dimensions.body).toBeLessThanOrEqual(dimensions.viewport + 1);
});

test('skip navigation is keyboard reachable', async ({ page }) => {
  await page.goto('/');
  await page.keyboard.press('Tab');
  await expect(page.locator('a.skip')).toBeFocused();
});

test('page load remains same-origin and does not request third-party resources', async ({ page }) => {
  const externalRequests = [];
  page.on('request', request => {
    const url = request.url();
    if (!/^https?:/.test(url)) return;
    const requested = new URL(url);
    if (requested.origin !== 'http://127.0.0.1:4173') externalRequests.push(url);
  });
  await page.goto('/#cefr-vocabulary');
  await page.waitForLoadState('networkidle');
  expect(externalRequests).toEqual([]);
});
