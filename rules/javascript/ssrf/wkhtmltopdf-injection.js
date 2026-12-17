const wkhtmltopdf = require('wkhtmltopdf');
const documents = require('./http-app')();

documents.get('/print', (req, res) => {
  // ruleid: vygl.javascript.ssrf.wkhtmltopdf-injection
  wkhtmltopdf(req.query.address, { pageSize: 'A4' }).pipe(res);
});

documents.post('/statement', (req, res) => {
  const html = '<section>' + req.body.memo + '</section>';
  // ruleid: vygl.javascript.ssrf.wkhtmltopdf-injection
  wkhtmltopdf(html).pipe(res);
});

async function koaPrint(ctx, next) {
  // ruleid: vygl.javascript.ssrf.wkhtmltopdf-injection
  ctx.body = renderers.wkhtmltopdf(ctx.query.address);
  await next();
}

documents.get('/print/checked', (req, res) => {
  // ok: vygl.javascript.ssrf.wkhtmltopdf-injection
  wkhtmltopdf(allowlistUrl(req.query.address), { pageSize: 'A4' }).pipe(res);
});

documents.get('/terms', (req, res) => {
  // ok: vygl.javascript.ssrf.wkhtmltopdf-injection
  wkhtmltopdf('https://www.example.com/legal/terms.html', { orientation: req.query.layout }).pipe(res);
});

documents.get('/receipt', (req, res) => {
  // ok: vygl.javascript.ssrf.wkhtmltopdf-injection
  pdfKitRender(req.query.address).pipe(res);
});
