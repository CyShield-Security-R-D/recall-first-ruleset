const http = require('http');
const reportRouter = makeRouter();

const EXPORTERS = { csv: './exporters/csv', pdf: './exporters/pdf' };

reportRouter.get('/export/:kind', (req, res) => {
  // ruleid: vygl.javascript.code-injection.require-tainted-request
  const exporter = require('./exporters/' + req.params.kind);
  res.send(exporter.run());
});

function loadLocale(request, reply) {
  const lang = request.headers['accept-language'];
  // ruleid: vygl.javascript.code-injection.require-tainted-request
  const located = require.resolve(`../i18n/${lang}.json`);
  reply.json({ located });
}

reportRouter.post('/widgets', async (req, res) => {
  const widgetName = req.body.widget;
  // ruleid: vygl.javascript.code-injection.require-tainted-request
  const widget = await import(widgetName);
  res.json(widget.describe());
});

reportRouter.get('/safe-export', (req, res) => {
  // ok: vygl.javascript.code-injection.require-tainted-request
  const csv = require('./exporters/csv');
  const chosen = req.query.kind === 'pdf' ? 'pdf' : 'csv';
  res.send(csv.run(chosen));
});

function loadFromConfig(settings) {
  // ok: vygl.javascript.code-injection.require-tainted-request
  return require(settings.driverModule);
}

reportRouter.get('/static-import', async (req, res) => {
  // ok: vygl.javascript.code-injection.require-tainted-request
  const pdf = await import('./exporters/pdf');
  res.send(pdf.run(req.query.title));
});
