import { test, expect } from '@playwright/test';
import { readFile } from 'node:fs/promises';
import path from 'node:path';
import AxeBuilder from '@axe-core/playwright';

const build = process.env.HEADER_TEST_BUILD || path.resolve('_site');
const assets = path.join(build, 'assets/global-header/v1');
const labels = ['Essays', 'Stories & Folklore', 'Games & Worlds', 'Tools', 'Learn', 'About'];
// Real-looking test origins must never submit production analytics.
test.beforeEach(async ({ context }) => {
  await context.route(/googletagmanager\.com|google-analytics\.com|clarity\.ms|cloudflareinsights\.com|\/cdn-cgi\/rum/, route => route.abort());
  await context.route('https://tedt.org/assets/analytics/v1/analytics.js', route => route.fulfill({ contentType: 'text/javascript', body: '' }));
});
async function sharedAssets(page, transform = value => value) {
  await page.route('https://tedt.org/assets/global-header/v1/**', async route => {
    const file = new URL(route.request().url()).pathname.split('/').pop();
    const body = await readFile(path.join(assets, file));
    await route.fulfill({ body: file === 'header.js' ? transform(body.toString()) : body,
      contentType: file.endsWith('.js') ? 'text/javascript' : file.endsWith('.css') ? 'text/css' : 'image/svg+xml' });
  });
}
async function ready(page) { await expect(page.locator('tedt-global-header')).toHaveAttribute('data-ready', 'true'); }

test('six-section navigation, accessible disclosure, focus, and isolated styling', async ({ page }) => {
  await sharedAssets(page); await page.goto('/essays/'); await ready(page);
  const header = page.locator('tedt-global-header');
  await expect(header.locator('.section-link')).toHaveText(labels);
  const disclosure = header.getByRole('button', { name: 'Show Essays menu', exact: true });
  await disclosure.click(); await expect(disclosure).toHaveAttribute('aria-expanded', 'true');
  await expect(header.getByRole('link', { name: 'Yesterday in AI' })).toBeVisible();
  await page.keyboard.press('Escape'); await expect(disclosure).toBeFocused();
  await expect(disclosure).toHaveAttribute('aria-expanded', 'false');
  for (const node of await header.locator('.section-link, .disclosure, .theme button').all()) {
    const box = await node.boundingBox(); expect(box.height).toBeGreaterThanOrEqual(44);
  }
  const results = await new AxeBuilder({ page }).include('tedt-global-header').analyze();
  expect(results.violations).toEqual([]);
  await page.addStyleTag({ content: 'a, button { font-size:60px !important; background:red !important; }' });
  expect(await header.locator('.section-link').first().evaluate(node => getComputedStyle(node).fontSize)).toBe('15px');
});

for (const width of [375, 768, 1024, 1199, 1200, 1440]) {
  test(`responsive navigation fits at ${width}px`, async ({ page }) => {
    await page.setViewportSize({ width, height: 900 }); await sharedAssets(page); await page.goto('/learn/'); await ready(page);
    const header = page.locator('tedt-global-header'); const toggle = header.getByRole('button', { name: 'Toggle navigation' });
    if (width < 1200) { await toggle.click(); await expect(toggle).toHaveAttribute('aria-expanded', 'true'); }
    else await expect(toggle).toBeHidden();
    for (const link of await header.locator('.section-link').all()) {
      await expect(link).toBeVisible(); const box = await link.boundingBox();
      expect(box.x).toBeGreaterThanOrEqual(0); expect(box.x + box.width).toBeLessThanOrEqual(width);
    }
    const bar = await header.locator('.bar').boundingBox(); expect(bar.height).toBe(70);
    expect(await page.locator('#main-content').evaluate(node => node.getBoundingClientRect().top)).toBeGreaterThanOrEqual(70);
  });
}

test('fallback works when JavaScript or the shadow stylesheet cannot load', async ({ browser, page }) => {
  const context = await browser.newContext({ javaScriptEnabled: false }); const noJS = await context.newPage();
  await noJS.goto(new URL('/stories/', test.info().project.use.baseURL).href);
  await expect(noJS.getByRole('navigation', { name: 'Primary', exact: true }).getByRole('link', { name: 'Stories & Folklore' })).toBeVisible();
  await context.close();
  await sharedAssets(page);
  await page.route('https://tedt.org/assets/global-header/v1/header.css', route => route.abort());
  await page.goto('/stories/');
  await expect(page.locator('tedt-global-header .tedt-header-fallback')).toBeVisible();
  await expect(page.locator('tedt-global-header .tedt-header-fallback').getByRole('link', { name: 'Tools', exact: true })).toHaveAttribute('href', 'https://tools.tedt.org/');
});

test('appearance follows visitors between real subdomain origins and rechecks on focus', async ({ context }) => {
  const source = await readFile(path.join(build, 'essays/index.html'), 'utf8');
  const header = source.match(/<tedt-global-header\b[\s\S]*?<\/tedt-global-header>/)?.[0];
  expect(header).toBeTruthy();
  // The consumer fixture needs the shared header, while the Essays document's
  // relative styles and images belong to tedt.org, not these consumer hosts.
  const consumer = `<!doctype html><html lang="en"><head><meta charset="utf-8">
    <link rel="stylesheet" href="https://tedt.org/assets/global-header/v1/embed.css">
    <script defer src="https://tedt.org/assets/global-header/v1/header.js"></script>
    </head><body>${header}<main>Consumer appearance fixture</main></body></html>`;
  const unexpectedConsumerRequests = [];
  await context.route(/^https:\/\/(?:busy|tools)\.tedt\.org\//, route => {
    unexpectedConsumerRequests.push(route.request().url());
    return route.abort();
  });
  for (const host of ['busy.tedt.org', 'tools.tedt.org']) {
    await context.route(`https://${host}/`, route => route.fulfill({ body: consumer, contentType: 'text/html' }));
  }
  const first = await context.newPage(); await sharedAssets(first); await first.goto('https://busy.tedt.org/'); await ready(first);
  await first.locator('tedt-global-header').getByRole('button', { name: 'Dark', exact: true }).click();
  const cookie = (await context.cookies()).find(item => item.name === 'tedt-appearance');
  expect(cookie.domain).toBe('.tedt.org'); expect(cookie.secure).toBe(true); expect(cookie.sameSite).toBe('Lax');
  const second = await context.newPage(); await sharedAssets(second); await second.goto('https://tools.tedt.org/'); await ready(second);
  await expect(second.locator('html')).toHaveAttribute('data-theme', 'dark');
  await second.locator('tedt-global-header').getByRole('button', { name: 'Light', exact: true }).click();
  await first.evaluate(() => window.dispatchEvent(new Event('focus')));
  await expect(first.locator('html')).toHaveAttribute('data-theme', 'light');
  await second.locator('tedt-global-header').getByRole('button', { name: 'System', exact: true }).click();
  await second.emulateMedia({ colorScheme: 'dark' }); await expect(second.locator('html')).toHaveAttribute('data-theme', 'dark');
  expect(unexpectedConsumerRequests).toEqual([]);
});

test('central updates reach unchanged consumer HTML and iframe headers are suppressed', async ({ page }) => {
  let updated = false;
  await sharedAssets(page, source => updated ? source.replace('"Essays"', '"Essays updated"') : source);
  await page.goto('/essays/'); await ready(page);
  updated = true; await page.reload(); await ready(page);
  await expect(page.locator('tedt-global-header .section-link').first()).toHaveText('Essays updated');
  await page.evaluate(() => {
    const frame = document.createElement('iframe'); frame.src = '/essays/'; document.body.append(frame);
  });
  await expect(page.frameLocator('iframe').locator('tedt-global-header')).toBeHidden();
});

test('landing artwork follows shared Light, Dark, and System choices', async ({ page }) => {
  await sharedAssets(page); await page.emulateMedia({ colorScheme: 'light' });
  await page.goto('/essays/'); await ready(page);
  const image = page.locator('.tedt-section-hero img');
  await expect.poll(() => image.evaluate(node => node.complete && node.naturalWidth > 0)).toBe(true);
  await expect.poll(() => image.evaluate(node => node.currentSrc.includes('-dark'))).toBe(false);
  await page.locator('tedt-global-header').getByRole('button', { name: 'Dark', exact: true }).click();
  await expect.poll(() => image.evaluate(node => node.currentSrc.includes('-dark') && node.complete && node.naturalWidth > 0)).toBe(true);
  await page.reload(); await ready(page);
  await expect.poll(() => image.evaluate(node => node.currentSrc.includes('-dark') && node.complete)).toBe(true);
  await page.locator('tedt-global-header').getByRole('button', { name: 'System', exact: true }).click();
  await expect.poll(() => image.evaluate(node => node.currentSrc.includes('-dark'))).toBe(false);
  await page.emulateMedia({ colorScheme: 'dark' });
  await expect.poll(() => image.evaluate(node => node.currentSrc.includes('-dark') && node.complete)).toBe(true);
  for (const [section, groups] of [['essays', 5], ['stories', 5], ['games', 5], ['learn', 4], ['about-ted', 4]]) {
    await page.goto('/' + section + '/');
    await expect(page.locator('.tedt-section-hero picture')).toHaveCount(1);
    await expect(page.locator('.tedt-group-artwork picture')).toHaveCount(groups);
    await expect(page.locator('picture[data-tedt-artwork] source[data-tedt-dark]')).toHaveCount(groups + 1);
  }
});

test('Gamma World paper follows the header theme and DotMatrix stays on creature sheets', async ({ page, request }) => {
  const directory = await request.get('/category/bestiary/');
  expect(directory.ok()).toBe(true);
  const listing = await directory.text();
  expect(listing).not.toContain('gamma-world-bestiary.css');
  expect(listing).not.toContain('gamma-world-print.js');

  await page.route('https://**/*', route => route.abort());
  await sharedAssets(page);
  await page.emulateMedia({ colorScheme: 'light' });
  await page.goto('/Gamma-World-Bestiary/Abomination.html');
  await ready(page);
  const sheet = page.locator('#paper_printarea');
  const appearance = () => sheet.evaluate(node => {
    const style = getComputedStyle(node);
    return { paper: style.backgroundImage, ink: style.color };
  });
  const choose = name => page.locator('tedt-global-header').getByRole('button', { name, exact: true }).click();
  await expect(sheet.locator('h1 .category-title')).toHaveCSS('font-family', /DotMatrix Mono/);
  await expect(sheet.locator('.gw-stats dd').first()).toHaveCSS('font-family', /DotMatrix Mono/);
  const artwork = sheet.getByRole('img', { name: 'Abomination', exact: true });
  const dots = sheet.locator('#gw-illustration canvas');
  await expect(dots).toBeVisible();
  await expect(dots).toHaveAttribute('aria-hidden', 'true');
  await expect(artwork).toHaveCSS('opacity', '0');
  await expect(artwork).toHaveCSS('cursor', 'pointer');
  await artwork.click();
  await expect(artwork).toHaveCSS('opacity', '1');
  await expect(dots).toBeHidden();
  await expect(sheet.getByRole('button', { name: 'Show dot matrix' })).toBeVisible();
  await artwork.click();
  await expect(artwork).toHaveCSS('opacity', '0');
  await expect(dots).toBeVisible();
  await expect(sheet.getByRole('button', { name: 'Show original art' })).toBeVisible();
  // The pin strikes must leave some of the striped paper visible.
  expect(await dots.evaluate(canvas => {
    const pixels = canvas.getContext('2d').getImageData(0, 0, canvas.width, canvas.height).data;
    const alpha = pixels.filter((_, i) => i % 4 === 3);
    return alpha.includes(0) && alpha.includes(255);
  })).toBe(true);
  await expect(dots).toHaveCSS('filter', 'none');
  const light = await appearance();
  await choose('Dark');
  await expect(dots).toHaveCSS('filter', 'invert(1)');
  await sheet.getByRole('button', { name: 'Show original art' }).click();
  await expect(artwork).toHaveCSS('opacity', '1');
  await expect(dots).toBeHidden();
  await sheet.getByRole('button', { name: 'Show dot matrix' }).click();
  await expect(dots).toBeVisible();
  const dark = await appearance();
  expect(dark.paper).not.toBe(light.paper);
  expect(dark.ink).not.toBe(light.ink);
  await choose('System');
  await expect.poll(appearance).toEqual(light);
  await expect(dots).toHaveCSS('filter', 'none');
  await page.emulateMedia({ colorScheme: 'dark' });
  await expect.poll(appearance).toEqual(dark);
  await expect(dots).toHaveCSS('filter', 'invert(1)');
  await choose('Light');
  await expect.poll(appearance).toEqual(light);
});

test('Gamma World keeps the original illustration if canvas readback is blocked', async ({ page }) => {
  await page.route('https://**/*', route => route.abort());
  await page.addInitScript(() => {
    CanvasRenderingContext2D.prototype.getImageData = () => { throw new DOMException('Blocked', 'SecurityError'); };
  });
  await page.goto('/Gamma-World-Bestiary/Abomination.html');
  const image = page.locator('#gw-illustration img');
  await image.evaluate(node => node.decode());
  await expect(image).not.toHaveCSS('cursor', 'pointer');
  await image.click();
  await expect(image).toHaveCSS('opacity', '1');
  await expect(page.locator('#gw-illustration canvas')).toBeHidden();
  await expect(page.locator('.gw-art-toggle')).toBeHidden();
});

test('folklore custom domain keeps Stories navigation and its own appearance cookie', async ({ context }) => {
  const consumer = `<!doctype html><html lang="en"><head><meta charset="utf-8"><script defer src="https://tedt.org/assets/global-header/v1/header.js"></script></head><body><tedt-global-header site="folklore" section="stories"><nav aria-label="Primary"><a href="https://tedt.org/">Ted Tschopp</a></nav></tedt-global-header><main>Folklore consumer</main></body></html>`;
  await context.route('https://folklore.tschopp.org/', route => route.fulfill({ contentType: 'text/html', body: consumer }));
  const page = await context.newPage();
  await sharedAssets(page);
  await page.goto('https://folklore.tschopp.org/');
  await ready(page);
  await expect(page.locator('tedt-global-header').getByRole('link', { name: 'Stories & Folklore', exact: true })).toHaveAttribute('data-active', 'true');
  await page.locator('tedt-global-header').getByRole('button', { name: 'Dark', exact: true }).click();
  const cookie = (await context.cookies('https://folklore.tschopp.org/')).find(item => item.name === 'tedt-appearance');
  expect(cookie.domain).toBe('folklore.tschopp.org');
  expect(cookie.secure).toBe(true);
  expect((await context.cookies('https://tedt.org/')).some(item => item.name === 'tedt-appearance')).toBe(false);
});
