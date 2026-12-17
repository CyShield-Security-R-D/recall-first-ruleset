const util = require('util');
const svc = require('./service-router')();

svc.post('/tickets', (req, res) => {
  // ruleid: vygl.javascript.injection.unsafe-format-string
  console.log(req.body.subject, req.ip);
  res.sendStatus(201);
});

svc.get('/search', (req, res) => {
  const banner = 'search term: ' + req.query.term;
  // ruleid: vygl.javascript.injection.unsafe-format-string
  console.warn(banner, Date.now());
  // ruleid: vygl.javascript.injection.unsafe-format-string
  const line = util.format(`[${req.headers.referer}] took %dms`, elapsed());
  res.send(line);
});

function cliEntry() {
  const template = process.argv[2];
  // ruleid: vygl.javascript.injection.unsafe-format-string
  console.error(template, process.pid);
}

svc.get('/audit', (req, res) => {
  // ok: vygl.javascript.injection.unsafe-format-string
  console.log('audit lookup for %s from %s', req.query.account, req.ip);
  // ok: vygl.javascript.injection.unsafe-format-string
  console.info(req.query.account);
  // ok: vygl.javascript.injection.unsafe-format-string
  const line = util.format('account=%s ts=%d', req.query.account, Date.now());
  res.send(line);
});

function cliEntryFixed() {
  // ok: vygl.javascript.injection.unsafe-format-string
  console.error('started with template %j (pid %d)', process.argv[2], process.pid);
}
