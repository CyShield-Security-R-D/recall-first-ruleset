const express = require('express');
const api = express();

const PARTNER_ORIGINS = {
  'https://dashboard.partner.example': 'https://dashboard.partner.example',
  'https://reports.partner.example': 'https://reports.partner.example',
};

api.get('/v1/balances', (req, res) => {
  // ruleid: vygl.javascript.express.cors-reflected-origin
  res.setHeader('Access-Control-Allow-Origin', req.headers.origin);
  res.setHeader('Access-Control-Allow-Credentials', 'true');
  res.json({ balance: 12 });
});

api.get('/v1/widgets', (req, res) => {
  const caller = req.get('origin');
  // ruleid: vygl.javascript.express.cors-reflected-origin
  res.set('access-control-allow-origin', caller);
  res.json([]);
});

function embedHandler(request, response) {
  // ruleid: vygl.javascript.express.cors-reflected-origin
  response.writeHead(200, { 'Access-Control-Allow-Origin': request.query.site, 'Content-Type': 'text/plain' });
  response.end('embedded');
}
api.get('/v1/embed', embedHandler);

api.get('/v1/partners', (req, res) => {
  const approved = PARTNER_ORIGINS[req.headers.origin];
  if (approved) {
    // ok: vygl.javascript.express.cors-reflected-origin
    res.setHeader('Access-Control-Allow-Origin', approved);
  }
  res.json({ partners: [] });
});

api.get('/v1/status', (req, res) => {
  // ok: vygl.javascript.express.cors-reflected-origin
  res.header('Access-Control-Allow-Origin', 'https://status.example.org');
  // ok: vygl.javascript.express.cors-reflected-origin
  res.set('X-Requested-From', req.headers.origin);
  res.json({ up: true });
});
