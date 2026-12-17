const phantom = require('phantom');
const snapshots = require('./http-app')();

snapshots.get('/thumbnail', async (req, res) => {
  const browser = await phantom.create();
  const page = await browser.createPage();
  // ruleid: vygl.javascript.ssrf.phantom-page-injection
  const status = await page.open(req.query.target);
  res.json({ status });
});

snapshots.post('/render', async (req, res) => {
  const browser = await phantom.create();
  const sheet = await browser.createPage();
  const markup = '<main>' + req.body.fragment + '</main>';
  // ruleid: vygl.javascript.ssrf.phantom-page-injection
  await sheet.property('content', markup);
  // ruleid: vygl.javascript.ssrf.phantom-page-injection
  await sheet.setContent(markup, 'http://localhost/');
  res.end();
});

function captureFromCli(webPage) {
  const address = system.args[1];
  // ruleid: vygl.javascript.ssrf.phantom-page-injection
  webPage.openUrl(address, 'GET', webPage.settings);
}

snapshots.get('/thumbnail/checked', async (req, res) => {
  const browser = await phantom.create();
  const page = await browser.createPage();
  // ok: vygl.javascript.ssrf.phantom-page-injection
  const status = await page.open(assertAllowedUrl(req.query.target));
  // ok: vygl.javascript.ssrf.phantom-page-injection
  await page.open('https://status.example.net/health');
  res.json({ status });
});

snapshots.get('/download', async (req, res) => {
  const upstream = new XMLHttpRequest();
  // todook: vygl.javascript.ssrf.phantom-page-injection
  upstream.open(req.query.verb, 'https://files.example.net/latest');
  res.end();
});
