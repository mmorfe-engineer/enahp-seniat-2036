import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';

async function downloadText(page, selector) {
  const download = page.waitForEvent('download');
  await page.locator(selector).click();
  const file = await download;
  return { text: await readFile(await file.path(), 'utf8'), name: file.suggestedFilename() };
}

export async function verificarAtlas(page, baseURL) {
  const base = new URL(baseURL);
  if (!base.pathname.endsWith('/')) base.pathname += '/';
  await page.goto(new URL('datos.html?serie=fdi&desde=2024&hasta=2026', base).href);
  await page.waitForSelector('#atlas-figure:not([hidden])');
  assert.equal(await page.locator('#series-select').inputValue(), 'fdi');
  assert.equal(await page.locator('#series-table tr').count(), 3);
  assert.deepEqual(await page.locator('#series-table tr td:first-of-type').allTextContents(),
    ['Histórico', 'Estimación', 'Proyección']);
  await page.locator('#series-chart svg').focus();
  await page.keyboard.press('ArrowRight');
  assert.equal(await page.locator('#series-chart svg').getAttribute('aria-valuenow'), '2025');
  assert.match(await page.locator('#atlas-readout').textContent(), /2025 · Estimación/);
  assert.equal(await page.locator('#series-chart g[aria-hidden="true"]').getAttribute('visibility'), 'visible');
  const filtered = await downloadText(page, '#atlas-json');
  assert.equal(filtered.name, 'fdi-2024-2026.json');
  const observations = JSON.parse(filtered.text);
  assert.deepEqual(observations.map(row => row.valor), [-2.5, -0.8, 2.6]);
  assert(observations.every(row => row.pagina === 95 && row.linea_fuente_txt === 2565));
  const csv = await downloadText(page, '#atlas-csv');
  assert.equal(csv.text.trim().split(/\r?\n/).length, 4);
  assert.match(csv.text, /"IED, neta"/);

  const options = await page.locator('#series-select option').evaluateAll(list => list.map(o => o.value));
  assert.equal(options.length, 18);
  let total = 0;
  for (const id of options) {
    await page.selectOption('#series-select', id);
    total += await page.locator('#series-table tr').count();
    assert(await page.locator('#series-source').textContent());
    assert(await page.locator('#atlas-chapters a').getAttribute('href'));
    assert(!await page.locator('#series-chart svg').evaluate(svg => /NaN|Infinity/.test(svg.outerHTML)));
  }
  assert.equal(total, 304);
  await page.selectOption('#series-select','imports');
  await page.selectOption('#atlas-start', '2025');
  await page.selectOption('#atlas-end', '2025');
  assert.equal(await page.locator('#series-table tr').count(), 1);
  assert(await page.locator('#atlas-end option[value="2024"]').isDisabled());
  assert(await page.locator('#atlas-start option[value="2026"]').isDisabled());
  await page.locator('#series-source a').click();
  assert(await page.locator('#atlas-source').evaluate(el => el.open));
  assert.match(await page.locator('#atlas-source-row').textContent(), /-17[.,]5/);
  assert.match(await page.locator('#series-table').textContent(), /17[.,]5/);
  const full = await downloadText(page, 'a[download][href="datos/series.json"]');
  assert.equal(Object.keys(JSON.parse(full.text)).length, 18);
  const fullCsv = await downloadText(page, 'a[download][href="datos/series.csv"]');
  assert.equal(fullCsv.text.trim().split(/\r?\n/).length, 305);
  await page.goto(new URL('datos.html?serie=__proto__&desde=9000&hasta=abc', base).href);
  await page.waitForSelector('#atlas-figure:not([hidden])');
  assert.equal(await page.locator('#series-select').inputValue(), 'non_oil_pct');
  assert.equal(await page.locator('#series-table tr').count(), 16);
}
