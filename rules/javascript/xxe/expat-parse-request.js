const expat = require('node-expat');
const feeds = require('./http-app')();

feeds.post('/import/catalog', (req, res) => {
  const reader = new expat.Parser('UTF-8');
  reader.on('startElement', (tag) => res.write(tag));
  // ruleid: vygl.javascript.xxe.expat-parse-request
  reader.parse(req.body.catalogXml);
  res.end();
});

feeds.put('/import/stream', (req, res) => {
  const reader = expat.createParser();
  const chunk = req.rawBody;
  // ruleid: vygl.javascript.xxe.expat-parse-request
  reader.write(chunk);
  res.sendStatus(202);
});

function quickCheck(request, reply) {
  // ruleid: vygl.javascript.xxe.expat-parse-request
  const wellFormed = new expat.Parser('UTF-8').parse(request.query.doc);
  reply.json({ wellFormed });
}

feeds.post('/import/catalog/checked', (req, res) => {
  const reader = new expat.Parser('UTF-8');
  // ok: vygl.javascript.xxe.expat-parse-request
  reader.parse(stripDoctype(req.body.catalogXml));
  // ok: vygl.javascript.xxe.expat-parse-request
  reader.parse('<catalog version="1"></catalog>');
  res.end();
});

feeds.post('/import/settings', (req, res) => {
  const reader = new expat.Parser('UTF-8');
  // ok: vygl.javascript.xxe.expat-parse-request
  reader.parse(loadBundledSchema());
  // todook: vygl.javascript.xxe.expat-parse-request
  const settings = JSON.parse(req.body.settings);
  res.json(settings);
});
