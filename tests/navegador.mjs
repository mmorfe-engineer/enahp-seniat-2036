import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { mkdir, rm, writeFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright-core';
import { verificarAtlas } from './atlas.mjs';

const require = createRequire(import.meta.url);
const axeSource = require('axe-core').source;

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const EVIDENCE = path.join(ROOT, 'evidencia');

const PAGES = [
  'index.html',
  'datos.html',
  'biblioteca.html',
  'buscar.html',
  'fuentes.html',
  ...Array.from({ length: 10 }, (_, i) => `capitulos/${String(i + 1).padStart(2, '0')}.html`),
];

const VIEWPORTS = [
  { name: 'desktop', width: 1440, height: 900 },
  { name: 'tablet', width: 768, height: 1024 },
  { name: 'mobile-430', width: 430, height: 932 },
  { name: 'mobile-390', width: 390, height: 844 },
  { name: 'mobile-360', width: 360, height: 800 },
  { name: 'mobile-320', width: 320, height: 568 },
];

const AXE_PAGES = [
  'index.html',
  'capitulos/02.html',
  'capitulos/07.html',
  'datos.html',
  'biblioteca.html',
  'buscar.html',
  'fuentes.html',
];

const SCREENSHOTS = [
  { route: 'index.html', vp: 'desktop', file: 'portada-1440.png', fullPage: true },
  { route: 'index.html', vp: 'tablet', file: 'portada-768.png', fullPage: false },
  { route: 'index.html', vp: 'mobile-430', file: 'portada-430.png', fullPage: false },
  { route: 'index.html', vp: 'mobile-390', file: 'portada-390.png', fullPage: true },
  { route: 'index.html', vp: 'mobile-360', file: 'portada-360.png', fullPage: false },
  { route: 'index.html', vp: 'mobile-320', file: 'portada-320.png', fullPage: false },
  { route: 'capitulos/01.html', vp: 'desktop', file: 'cap01-direccion-1440.png', fullPage: true },
  { route: 'capitulos/02.html', vp: 'desktop', file: 'cap02-moda-1440.png', fullPage: true },
  { route: 'capitulos/03.html', vp: 'desktop', file: 'cap03-reforma-1440.png', fullPage: true },
  { route: 'capitulos/06.html', vp: 'desktop', file: 'cap06-inflacion-1440.png', fullPage: true },
  { route: 'capitulos/07.html', vp: 'desktop', file: 'cap07-fiscal-asesor-1440.png', fullPage: true },
  { route: 'capitulos/07.html', vp: 'tablet', file: 'cap07-fiscal-asesor-768.png', fullPage: false },
  { route: 'capitulos/07.html', vp: 'mobile-390', file: 'cap07-fiscal-asesor-390.png', fullPage: true },
  { route: 'capitulos/07.html', vp: 'mobile-320', file: 'cap07-fiscal-asesor-320.png', fullPage: false },
  { route: 'capitulos/08.html', vp: 'desktop', file: 'cap08-aduanas-1440.png', fullPage: true },
  { route: 'capitulos/09.html', vp: 'desktop', file: 'cap09-comercio-1440.png', fullPage: true },
  { route: 'capitulos/10.html', vp: 'desktop', file: 'cap10-inversion-1440.png', fullPage: true },
  { route: 'datos.html', vp: 'desktop', file: 'explorador-1440.png', fullPage: true },
  { route: 'datos.html', vp: 'mobile-390', file: 'explorador-390.png', fullPage: true },
  { route: 'datos.html', vp: 'mobile-320', file: 'explorador-320.png', fullPage: false },
  { route: 'biblioteca.html', vp: 'desktop', file: 'biblioteca-1440.png', fullPage: true },
];

function startServer() {
  return new Promise((resolve, reject) => {
    const proc = spawn('python3', [path.join(ROOT, 'scripts/servir.py'), '--port', '0'], {
      cwd: ROOT,
      stdio: ['ignore', 'pipe', 'pipe'],
    });
    let out = '';
    const timer = setTimeout(() => reject(new Error('Timeout al iniciar servir.py')), 10000);
    proc.stdout.on('data', chunk => {
      out += chunk.toString();
      const match = out.match(/http:\/\/127\.0\.0\.1:\d+\/enahp-seniat-2036\//);
      if (match) {
        clearTimeout(timer);
        resolve({ proc, baseURL: match[0] });
      }
    });
    proc.stderr.on('data', chunk => {
      // SimpleHTTPRequestHandler logs to stderr; ignore normal 200 logs
      const msg = chunk.toString();
      if (/Traceback|Error:/i.test(msg)) {
        clearTimeout(timer);
        reject(new Error(msg));
      }
    });
    proc.on('exit', code => {
      if (code && code !== 0) reject(new Error(`servir.py salió con código ${code}`));
    });
  });
}

async function findExecutable() {
  const candidates = [
    process.env.CHROMIUM_PATH,
    '/snap/bin/chromium',
    '/usr/bin/chromium',
    '/usr/bin/chromium-browser',
    '/usr/bin/google-chrome',
  ].filter(Boolean);
  const { access } = await import('node:fs/promises');
  for (const p of candidates) {
    try {
      await access(p);
      return p;
    } catch {}
  }
  return undefined;
}

async function run() {
  const downloadsDir = path.join(ROOT, 'test-results/downloads');
  await mkdir(EVIDENCE, { recursive: true });
  await mkdir(downloadsDir, { recursive: true });
  const { proc, baseURL } = await startServer();
  const executablePath = await findExecutable();
  const browser = await chromium.launch({
    executablePath,
    downloadsPath: downloadsDir,
    headless: true,
    args: ['--no-sandbox', '--disable-dev-shm-usage'],
  });

  const report = {
    timestamp: new Date().toISOString(),
    baseURL,
    renders: 0,
    consoleErrors: [],
    pageErrors: [],
    failedLocalRequests: [],
    overflows: [],
    brokenImages: [],
    invalidSvgs: [],
    svgInternalOverflows: [],
    axeResults: [],
    interactiveChecks: {},
    screenshots: [],
  };

  try {
    const context = await browser.newContext({ acceptDownloads: true });
    // Block external youtube iframe network loads so offline/CI stays deterministic
    await context.route(/^https:\/\/(www\.)?youtube(-nocookie)?\.com\//, route =>
      route.fulfill({ status: 200, contentType: 'text/html', body: '<!doctype html><title>YouTube Embed</title>' })
    );

    const page = await context.newPage();
    page.on('console', msg => {
      if (msg.type() === 'error') report.consoleErrors.push({ url: page.url(), text: msg.text() });
    });
    page.on('pageerror', err => {
      report.pageErrors.push({ url: page.url(), text: String(err) });
    });
    page.on('response', res => {
      if (res.url().startsWith(baseURL) && res.status() >= 400) {
        report.failedLocalRequests.push({ url: res.url(), status: res.status() });
      }
    });

    // 1. Matrix of 15 pages x 3 viewports = 45 real renders
    for (const vp of VIEWPORTS) {
      await page.setViewportSize({ width: vp.width, height: vp.height });
      for (const route of PAGES) {
        const url = new URL(route, baseURL).href;
        const res = await page.goto(url, { waitUntil: 'networkidle' });
        assert.equal(res.status(), 200, `HTTP ${res.status()} en ${url}`);
        if (route === 'datos.html') {
          await page.waitForSelector('#atlas-figure:not([hidden])');
        }
        report.renders += 1;

        const metrics = await page.evaluate(() => {
          const overflow = document.documentElement.scrollWidth - window.innerWidth;
          const brokenImgs = [...document.querySelectorAll('img')]
            .filter(img => !img.complete || img.naturalWidth === 0)
            .map(img => img.getAttribute('src'));
          const badSvgs = [...document.querySelectorAll('svg')]
            .filter(svg => /NaN|Infinity/.test(svg.outerHTML))
            .map((_, idx) => idx);
          return { overflow, brokenImgs, badSvgs };
        });

        if (metrics.overflow > 1) {
          report.overflows.push({ route, viewport: vp.name, px: metrics.overflow });
        }
        if (metrics.brokenImgs.length) {
          report.brokenImages.push({ route, viewport: vp.name, srcs: metrics.brokenImgs });
        }
        if (metrics.badSvgs.length) {
          report.invalidSvgs.push({ route, viewport: vp.name, count: metrics.badSvgs.length });
        }

        const shot = SCREENSHOTS.find(s => s.route === route && s.vp === vp.name);
        if (shot) {
          await page.screenshot({ path: path.join(EVIDENCE, shot.file), fullPage: shot.fullPage });
          report.screenshots.push(shot.file);
        }
      }
    }

    // 2. Interactive Atlas verification (18 series, 304 obs, keyboard, downloads)
    await page.setViewportSize({ width: 1440, height: 900 });
    await verificarAtlas(page, baseURL);
    // Also test thematic category pill switching
    await page.goto(new URL('datos.html', baseURL).href, { waitUntil: 'networkidle' });
    await page.waitForSelector('#atlas-figure:not([hidden])');
    await page.locator('.cat-pill[data-serie="inflation"]').click();
    assert.equal(await page.locator('#series-select').inputValue(), 'inflation');
    report.interactiveChecks.atlas = 'PASS (18 series, 304 observaciones, teclado, 4 descargas y filtros temáticos)';

    // 3. Interactive Search verification
    await page.goto(new URL('buscar.html?q=discrepancias', baseURL).href, { waitUntil: 'networkidle' });
    await page.waitForSelector('#search-results li');
    const searchCount = await page.locator('#search-results li').count();
    assert(searchCount >= 3, `Se esperaban >=3 resultados para "discrepancias", hubo ${searchCount}`);
    report.interactiveChecks.search = `PASS (${searchCount} resultados para "discrepancias")`;

    // 4. Interactive Interview Player & Timestamp deep-link
    await page.goto(new URL('index.html?t=812#entrevista', baseURL).href, { waitUntil: 'networkidle' });
    assert.match(await page.locator('#punto-inicio').textContent(), /13:32/);
    assert.match(await page.locator('#enlace-original').getAttribute('href'), /t=812s/);
    await page.locator('.audio-index a[data-time="1024"]').click();
    const iframeSrc = await page.locator('#player iframe').getAttribute('src');
    assert.match(iframeSrc, /youtube-nocookie\.com\/embed\/LJ_hK7-59F0.*start=1024/);
    report.interactiveChecks.interview = 'PASS (deep-link 13:32, salto por capítulo 17:04, embed youtube-nocookie)';

    // 5. Keyboard navigation (skip link & focus) + Mobile drawer + Fullscreen Zoom Lightbox
    await page.goto(new URL('capitulos/07.html', baseURL).href, { waitUntil: 'networkidle' });
    await page.keyboard.press('Tab');
    const firstFocus = await page.evaluate(() => document.activeElement?.getAttribute('href'));
    assert.equal(firstFocus, '#contenido', 'El primer Tab debe enfocar el enlace Saltar al contenido');
    report.interactiveChecks.keyboard = 'PASS (skip link enfocado con Tab)';

    // Mobile 390px: verify collapsible sidebar drawer & fullscreen zoom lightbox on diagrams and charts
    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto(new URL('capitulos/08.html', baseURL).href, { waitUntil: 'networkidle' });
    const drawerClosedOnMobile = await page.evaluate(() => !document.querySelector('.sidebar-drawer')?.open);
    assert.equal(drawerClosedOnMobile, true, 'El índice lateral debe iniciar colapsado en móvil');
    const zoomBtnsCap08 = await page.locator('.fig-zoom-btn').count();
    assert.equal(zoomBtnsCap08, 2, 'Cap. 08 debe tener 2 botones de ampliación con zoom');
    await page.locator('#figura-12 .fig-zoom-btn').click();
    await page.waitForSelector('dialog.figure-lightbox[open]');
    assert.equal(await page.locator('#lb-pct').textContent(), '150 %');
    await page.locator('.lb-btn[data-zoom="in"]').click();
    assert.equal(await page.locator('#lb-pct').textContent(), '200 %');
    await page.screenshot({ path: path.join(EVIDENCE, 'lightbox-zoom-390.png'), fullPage: false });
    report.screenshots.push('lightbox-zoom-390.png');
    await page.locator('.lb-btn[data-zoom="close"]').click();
    assert.equal(await page.locator('dialog.figure-lightbox[open]').count(), 0);

    // Verify zoom button on Atlas chart & Portada chart too
    await page.goto(new URL('datos.html', baseURL).href, { waitUntil: 'networkidle' });
    await page.waitForSelector('#atlas-figure:not([hidden])');
    assert.equal(await page.locator('#atlas-figure .fig-zoom-btn').count(), 1);
    await page.locator('#atlas-figure .fig-zoom-btn').click();
    await page.waitForSelector('dialog.figure-lightbox[open]');
    await page.locator('.lb-btn[data-zoom="close"]').click();
    await page.setViewportSize({ width: 1440, height: 900 });
    report.interactiveChecks.mobileAndLightbox = 'PASS (índice móvil colapsable + visor fullscreen 150%-200% en diagramas y gráficas)';

    // 6. Accessibility audit via axe-core (WCAG 2.0 / 2.1 AA)
    for (const route of AXE_PAGES) {
      await page.goto(new URL(route, baseURL).href, { waitUntil: 'networkidle' });
      if (route === 'datos.html') await page.waitForSelector('#atlas-figure:not([hidden])');
      await page.addScriptTag({ content: axeSource });
      const results = await page.evaluate(async () => {
        return await window.axe.run(document, {
          runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] },
        });
      });
      report.axeResults.push({
        route,
        passes: results.passes.length,
        violations: results.violations.map(v => ({
          id: v.id,
          impact: v.impact,
          help: v.help,
          nodes: v.nodes.length,
          targets: v.nodes.slice(0, 3).map(n => n.target),
        })),
      });
    }

    // 7. SVG internal text-vs-box overflow check across all 19 diagrams (OBS-08)
    const { readdir, readFile } = await import('node:fs/promises');
    const figDir = path.join(ROOT, 'site/assets/figuras');
    const svgFiles = (await readdir(figDir)).filter(f => f.endsWith('.svg')).sort();
    const fontSans = (await readFile(path.join(ROOT, 'site/assets/tipos/source-sans-3.woff2'))).toString('base64');
    const fontSerif = (await readFile(path.join(ROOT, 'site/assets/tipos/source-serif-4.woff2'))).toString('base64');
    const fontItalic = (await readFile(path.join(ROOT, 'site/assets/tipos/source-serif-4-italic.woff2'))).toString('base64');
    for (const sf of svgFiles) {
      const svgRaw = await readFile(path.join(figDir, sf), 'utf8');
      await page.setContent(`<!doctype html><html><head><style>
        @font-face{font-family:"Source Sans 3";src:url(data:font/woff2;base64,${fontSans}) format("woff2");font-weight:200 900}
        @font-face{font-family:"Source Serif 4";src:url(data:font/woff2;base64,${fontSerif}) format("woff2");font-weight:200 900}
        @font-face{font-family:"Source Serif 4";src:url(data:font/woff2;base64,${fontItalic}) format("woff2");font-weight:200 900;font-style:italic}
        body{margin:0}
      </style></head><body>${svgRaw}</body></html>`);
      await page.evaluate(() => document.fonts.ready);
      const issues = await page.evaluate(() => {
        const svg = document.querySelector('svg');
        const vb = svg.viewBox.baseVal;
        const rects = [...svg.querySelectorAll('rect')]
          .map(r => ({ x: r.x.baseVal.value, y: r.y.baseVal.value, w: r.width.baseVal.value, h: r.height.baseVal.value }))
          .filter(r => r.w > 30 && r.h > 18 && !(r.x === 0 && r.y === 0 && r.w >= vb.width - 1));
        const probs = [];
        for (const t of svg.querySelectorAll('text')) {
          const b = t.getBBox();
          const txt = t.textContent.trim();
          if (!txt) continue;
          if (b.x < 10 || b.x + b.width > vb.width - 10 || b.y < 0 || b.y + b.height > vb.height - 2) {
            probs.push(`CANVAS: "${txt}"`);
          }
          const cx = b.x + Math.min(12, b.width / 2);
          const cy = b.y + b.height / 2;
          const containers = rects
            .filter(r => cx >= r.x - 2 && cx <= r.x + r.w + 2 && cy >= r.y - 2 && cy <= r.y + r.h + 2)
            .sort((a, z) => (a.w * a.h) - (z.w * z.h));
          if (containers.length) {
            const c = containers[0];
            if (b.x < c.x + 2 || b.x + b.width > c.x + c.w - 3 || b.y < c.y + 1 || b.y + b.height > c.y + c.h - 1) {
              probs.push(`BOX: "${txt}"`);
            }
          }
        }
        return probs;
      });
      if (issues.length) report.svgInternalOverflows.push({ file: sf, issues });
    }

    await writeFile(path.join(EVIDENCE, 'qa-navegador.json'), JSON.stringify(report, null, 2) + '\n', 'utf8');

    assert.equal(report.consoleErrors.length, 0, `Errores de consola: ${JSON.stringify(report.consoleErrors)}`);
    assert.equal(report.pageErrors.length, 0, `Errores JS de página: ${JSON.stringify(report.pageErrors)}`);
    assert.equal(report.failedLocalRequests.length, 0, `Recursos locales fallidos: ${JSON.stringify(report.failedLocalRequests)}`);
    assert.equal(report.overflows.length, 0, `Desbordamientos horizontales: ${JSON.stringify(report.overflows)}`);
    assert.equal(report.brokenImages.length, 0, `Imágenes rotas: ${JSON.stringify(report.brokenImages)}`);
    assert.equal(report.invalidSvgs.length, 0, `SVG con NaN/Infinity: ${JSON.stringify(report.invalidSvgs)}`);
    assert.equal(report.svgInternalOverflows.length, 0, `Desbordamientos internos en SVG: ${JSON.stringify(report.svgInternalOverflows)}`);

    const totalViolations = report.axeResults.reduce((acc, r) => acc + r.violations.length, 0);
    if (totalViolations > 0) {
      console.error('Violaciones axe-core detectadas:', JSON.stringify(report.axeResults.filter(r => r.violations.length), null, 2));
      process.exitCode = 1;
    } else {
      console.log(
        `PASS navegador.mjs: ${report.renders} renderizados (15 páginas × ${VIEWPORTS.length} resoluciones), ` +
        `0 errores JS/red/overflow/img/svg, ${report.screenshots.length} capturas reales, ` +
        `0 violaciones WCAG AA (axe-core en ${AXE_PAGES.length} páginas).`
      );
    }
  } finally {
    await browser.close();
    proc.kill('SIGTERM');
    await rm(downloadsDir, { recursive: true, force: true });
  }
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
