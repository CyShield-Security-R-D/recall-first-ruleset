const wkhtmltoimage = require('wkhtmltoimage');
const cards = require('./http-app')();

cards.get('/badge', (req, res) => {
  // ruleid: vygl.javascript.ssrf.wkhtmltoimage-generate-injection
  wkhtmltoimage.generate(req.query.pageUrl, { output: '/tmp/badge.png' });
  res.sendStatus(202);
});

cards.post('/postcard', (req, res) => {
  const body = `<article><h1>${req.body.headline}</h1></article>`;
  // ruleid: vygl.javascript.ssrf.wkhtmltoimage-generate-injection
  wkhtmltoimage.generate(body).pipe(res);
});

function renderFromPrompt(nodeWkhtmltoimg) {
  const snippet = input('markup> ');
  // ruleid: vygl.javascript.ssrf.wkhtmltoimage-generate-injection
  return nodeWkhtmltoimg.generate(snippet, { format: 'jpg' });
}

cards.get('/badge/checked', (req, res) => {
  // ok: vygl.javascript.ssrf.wkhtmltoimage-generate-injection
  wkhtmltoimage.generate(validateUrl(req.query.pageUrl), { output: '/tmp/badge.png' });
  // ok: vygl.javascript.ssrf.wkhtmltoimage-generate-injection
  wkhtmltoimage.generate('<p>Thanks for signing up</p>', { output: '/tmp/thanks.png' });
  res.sendStatus(202);
});

cards.get('/coupon', (req, res) => {
  // todook: vygl.javascript.ssrf.wkhtmltoimage-generate-injection
  const code = couponCodes.generate(req.query.campaign);
  res.json({ code });
});
