// Link-preview and page-snapshot service for a team wiki.
const express = require('express');
const puppeteer = require('puppeteer');
const { chromium } = require('playwright');

const app = express();
app.use(express.json());

const STATUS_PAGE = 'https://status.wiki.example.test/';
const SNAPSHOT_HOSTS = new Set(['wiki.example.test', 'docs.example.test']);

async function freshPage() {
  const browser = await puppeteer.launch({ headless: 'new' });
  const page = await browser.newPage();
  await page.setViewport({ width: 1280, height: 800 });
  return { browser, page };
}

// Screenshot whatever address the caller passes in ?target=
app.get('/snapshot', async (req, res) => {
  const { browser, page } = await freshPage();
  try {
    // ruleid: vygl.javascript.node-stdlib.ssrf-puppeteer
    await page.goto(req.query.target, { waitUntil: 'networkidle2', timeout: 15000 });
    res.type('png').send(await page.screenshot({ fullPage: false }));
  } finally {
    await browser.close();
  }
});

// Printable PDF of a page on a caller-chosen host.
app.post('/print', async (req, res) => {
  const printUrl = 'https://' + req.body.host + '/print-view';
  const { browser, page } = await freshPage();
  // ruleid: vygl.javascript.node-stdlib.ssrf-puppeteer
  await page.goto(printUrl);
  const pdf = await page.pdf({ format: 'A4' });
  await browser.close();
  res.type('application/pdf').send(pdf);
});

// The headless page fetches the feed on the server's behalf.
app.post('/feed-peek', async function (req, res) {
  const { browser, page } = await freshPage();
  // ruleid: vygl.javascript.node-stdlib.ssrf-puppeteer
  const text = await page.evaluate((u) => fetch(u).then((r) => r.text()), req.body.feedUrl);
  await browser.close();
  res.json({ length: text.length, head: text.slice(0, 200) });
});

// Serverless thumbnailer: (event, context) handler using playwright.
exports.thumbnail = async (event, context) => {
  const { pageUrl } = JSON.parse(event.body);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  // ruleid: vygl.javascript.node-stdlib.ssrf-puppeteer
  await page.goto(pageUrl);
  const shot = await page.screenshot();
  await browser.close();
  return { statusCode: 200, isBase64Encoded: true, body: shot.toString('base64') };
};

// Fixed status page; the request only controls the viewport width.
app.get('/status-card', async (req, res) => {
  const width = Math.min(Number(req.query.w) || 800, 1600);
  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  await page.setViewport({ width, height: 600 });
  // ok: vygl.javascript.node-stdlib.ssrf-puppeteer
  await page.goto(STATUS_PAGE);
  res.type('png').send(await page.screenshot());
  await browser.close();
});

// Literal URL.
app.get('/health/render', async (req, res) => {
  const { browser, page } = await freshPage();
  // ok: vygl.javascript.node-stdlib.ssrf-puppeteer
  const resp = await page.goto('https://wiki.example.test/healthz');
  await browser.close();
  res.json({ ok: resp.ok() });
});

// Nightly warm-up job: URLs come from config, not from a request.
async function warmPreviews(pages) {
  const { browser, page } = await freshPage();
  for (const address of pages) {
    // ok: vygl.javascript.node-stdlib.ssrf-puppeteer
    await page.goto(address, { waitUntil: 'domcontentloaded' });
  }
  await browser.close();
}

// Host checked against an allowlist before navigating.
app.get('/snapshot-safe', async (req, res) => {
  const target = String(req.query.target || '');
  let parsed;
  try {
    parsed = new URL(target);
  } catch {
    return res.status(400).send('bad url');
  }
  if (parsed.protocol !== 'https:' || !SNAPSHOT_HOSTS.has(parsed.hostname)) {
    return res.status(403).send('host not allowed');
  }
  const { browser, page } = await freshPage();
  // todook: vygl.javascript.node-stdlib.ssrf-puppeteer
  await page.goto(parsed.href);
  res.type('png').send(await page.screenshot());
  await browser.close();
});

// Dashed header names need bracket access.
app.get('/proxy-render', async (req, res) => {
  const { browser, page } = await freshPage();
  // todoruleid: vygl.javascript.node-stdlib.ssrf-puppeteer
  await page.goto(req.headers['x-render-url']);
  res.send(await page.content());
  await browser.close();
});

module.exports = { app, warmPreviews };
