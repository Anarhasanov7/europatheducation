// Mobile-friendliness verification for europatheducation.eu (index.html)
// Usage: node .unlazy/verify-mobile.mjs [gate-id ...]
// Spins up a local static server, drives Chromium at iPhone + desktop viewports,
// prints PASS/FAIL per check. Exit 0 only if every requested check passes.
import { chromium } from 'playwright';
import { spawn } from 'node:child_process';
import { readdirSync, existsSync } from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const PORT = 8917;
const BASE = `http://127.0.0.1:${PORT}/index.html`;

const sleep = (ms) => new Promise(r => setTimeout(r, ms));

async function startServer() {
  const srv = spawn('python3', ['-m', 'http.server', String(PORT), '--bind', '127.0.0.1'], { cwd: ROOT, stdio: 'ignore' });
  for (let i = 0; i < 50; i++) {
    try { const r = await fetch(BASE); if (r.ok) return srv; } catch {}
    await sleep(200);
  }
  throw new Error('server did not start');
}

const results = [];
function report(id, ok, detail) {
  results.push({ id, ok, detail });
  console.log(`${ok ? 'PASS' : 'FAIL'} ${id} — ${detail}`);
}

async function newPage(browser, w, h) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, isMobile: w < 500, hasTouch: w < 500 });
  const page = await ctx.newPage();
  await page.goto(BASE, { waitUntil: 'networkidle' });
  return { ctx, page };
}

async function noHOverflow(page) {
  return page.evaluate(() => {
    const de = document.documentElement;
    return { scrollW: de.scrollWidth, clientW: de.clientWidth, ok: de.scrollWidth <= de.clientWidth + 1 };
  });
}

const only = process.argv.slice(2);
const want = (id) => only.length === 0 || only.includes(id);

const srv = await startServer();
// playwright npm version may not match the cached browser revision — resolve a real binary
async function launchBrowser() {
  try { return await chromium.launch(); } catch {}
  const cache = path.join(os.homedir(), 'Library/Caches/ms-playwright');
  const candidates = [];
  if (existsSync(cache)) {
    for (const d of readdirSync(cache).filter(d => d.startsWith('chromium_headless_shell-')).sort().reverse()) {
      candidates.push(path.join(cache, d, 'chrome-headless-shell-mac-arm64/chrome-headless-shell'));
    }
    for (const d of readdirSync(cache).filter(d => d.startsWith('chromium-')).sort().reverse()) {
      candidates.push(path.join(cache, d, 'chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing'));
    }
  }
  for (const exe of candidates) {
    if (existsSync(exe)) {
      try { return await chromium.launch({ executablePath: exe }); } catch {}
    }
  }
  throw new Error('no usable chromium executable found');
}
const browser = await launchBrowser();
try {
  // ── G3/G4: horizontal overflow at iPhone sizes ──
  for (const [id, w, h] of [['G3', 390, 844], ['G4', 375, 667]]) {
    if (!want(id)) continue;
    const { ctx, page } = await newPage(browser, w, h);
    const r = await noHOverflow(page);
    report(id, r.ok, `viewport ${w}x${h}: scrollWidth=${r.scrollW} clientWidth=${r.clientW}`);
    await ctx.close();
  }

  // ── G5: mobile menu opens/closes and links navigate ──
  if (want('G5')) {
    const { ctx, page } = await newPage(browser, 390, 844);
    const burger = page.locator('#navBurger');
    const menu = page.locator('#mobileMenu');
    const burgerVisible = await burger.isVisible();
    const linkCount = await menu.locator('a').count();
    await burger.click();
    await page.waitForTimeout(350);
    const opened = await menu.evaluate(el => el.classList.contains('open'));
    const bodyLocked = await page.evaluate(() => document.body.classList.contains('menu-open'));
    // click first section link -> menu should close
    await menu.locator('a[href="#packages"]').first().click();
    await page.waitForTimeout(350);
    const closed = await menu.evaluate(el => !el.classList.contains('open'));
    const hash = await page.evaluate(() => location.hash);
    report('G5', burgerVisible && linkCount >= 10 && opened && bodyLocked && closed && hash === '#packages',
      `burgerVisible=${burgerVisible} links=${linkCount} opened=${opened} bodyLocked=${bodyLocked} closedAfterNav=${closed} hash=${hash}`);
    await ctx.close();
  }

  // ── G6: form inputs >= 16px on mobile (no iOS focus zoom) ──
  if (want('G6')) {
    const { ctx, page } = await newPage(browser, 390, 844);
    const small = await page.evaluate(() => {
      const out = [];
      document.querySelectorAll('input, textarea, select').forEach(el => {
        const fs = parseFloat(getComputedStyle(el).fontSize);
        if (fs < 16) out.push(`${el.id || el.className}:${fs}px`);
      });
      return out;
    });
    report('G6', small.length === 0, small.length ? `sub-16px inputs: ${small.join(', ')}` : 'all inputs >= 16px');
    await ctx.close();
  }

  // ── G7: desktop regression at 1280px ──
  if (want('G7')) {
    const { ctx, page } = await newPage(browser, 1280, 800);
    const navUlVisible = await page.locator('nav > ul').isVisible();
    const burgerHidden = await page.locator('#navBurger').evaluate(el => getComputedStyle(el).display === 'none');
    const menuHidden = await page.locator('#mobileMenu').evaluate(el => getComputedStyle(el).display === 'none' || getComputedStyle(el).opacity === '0');
    const r = await noHOverflow(page);
    report('G7', navUlVisible && burgerHidden && menuHidden && r.ok,
      `navUl=${navUlVisible} burgerHidden=${burgerHidden} menuHidden=${menuHidden} hScroll=${!r.ok}`);
    await ctx.close();
  }

  // ── G10: full device matrix — no h-overflow + correct nav mode at every width ──
  if (want('G10')) {
    const matrix = [
      [320, 568, 'iPhone5'], [360, 800, 'Android'], [375, 667, 'iPhoneSE'],
      [390, 844, 'iPhone14'], [414, 896, 'iPhonePlus'], [568, 320, 'phone-land'],
      [768, 1024, 'iPad-port'], [834, 1112, 'iPadAir'], [1024, 768, 'iPad-land'],
      [1152, 864, 'small-laptop'], [1280, 800, 'laptop'], [1366, 768, 'common-laptop'],
      [1440, 900, 'desktop'], [1920, 1080, 'fullhd'],
    ];
    const fails = [];
    for (const [w, h, name] of matrix) {
      const { ctx, page } = await newPage(browser, w, h);
      const r = await page.evaluate(() => {
        const de = document.documentElement;
        const nav = document.querySelector('nav');
        const ul = nav.querySelector('ul');
        const burger = document.getElementById('navBurger');
        const cta = nav.querySelector('.cta');
        return {
          sw: de.scrollWidth, cw: de.clientWidth,
          ul: getComputedStyle(ul).display, bg: getComputedStyle(burger).display,
          ctaR: Math.round(cta.getBoundingClientRect().right),
        };
      });
      const hScroll = r.sw > r.cw + 1;
      const navBad = r.ul === 'none' ? r.bg !== 'flex' : r.ctaR > r.cw + 1;
      if (hScroll || navBad) fails.push(`${name}(${w}): hScroll=${hScroll} navBad=${navBad}`);
      await ctx.close();
    }
    report('G10', fails.length === 0, fails.length ? fails.join(' | ') : `${matrix.length} viewports clean`);
  }

  // ── G8: no JS errors on mobile load (third-party hotlink 403s are excluded —
  //    news thumbnails on external CDNs block embedding, unrelated to the page) ──
  if (want('G8')) {
    const { ctx, page } = await newPage(browser, 390, 844);
    const errors = [];
    page.on('console', m => {
      if (m.type() !== 'error') return;
      const t = m.text();
      if (t.startsWith('Failed to load resource')) return;
      errors.push(t.slice(0, 120));
    });
    page.on('pageerror', e => errors.push(String(e).slice(0, 120)));
    await page.reload({ waitUntil: 'networkidle' });
    await page.waitForTimeout(500);
    report('G8', errors.length === 0, errors.length ? errors.join(' | ') : 'no JS/console errors');
    await ctx.close();
  }
} finally {
  await browser.close();
  srv.kill();
}

const failed = results.filter(r => !r.ok);
if (failed.length === 0) console.log('MOBILE-OK');
process.exit(failed.length ? 1 : 0);
