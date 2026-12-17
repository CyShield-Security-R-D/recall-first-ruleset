const xml2json = require('xml2json');
const bridge = require('./http-app')();

bridge.post('/convert', (req, res) => {
  // ruleid: vygl.javascript.xxe.xml2json-tojson-request
  const converted = xml2json.toJson(req.body.document, { object: true });
  res.json(converted);
});

bridge.post('/webhooks/shipping', (req, res) => {
  const notice = req.rawBody;
  // ruleid: vygl.javascript.xxe.xml2json-tojson-request
  res.type('json').send(xml2json.toJson(notice));
});

function legacyConvert(request, reply) {
  // ruleid: vygl.javascript.xxe.xml2json-tojson-request
  reply.send(xml2json.parse(request.query.xml));
}

bridge.post('/convert/checked', (req, res) => {
  // ok: vygl.javascript.xxe.xml2json-tojson-request
  const converted = xml2json.toJson(sanitizeXml(req.body.document), { object: true });
  res.json(converted);
});

bridge.get('/sample', (req, res) => {
  // ok: vygl.javascript.xxe.xml2json-tojson-request
  const sample = xml2json.toJson('<order id="1"><line sku="A-1"/></order>');
  // ok: vygl.javascript.xxe.xml2json-tojson-request
  const back = xml2json.toXml(req.query.json);
  res.json({ sample, back });
});
