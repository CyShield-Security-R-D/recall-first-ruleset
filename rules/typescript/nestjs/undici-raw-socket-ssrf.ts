import express from 'express';
import * as undici from 'undici';
import * as net from 'net';
import * as tls from 'tls';

const app = express();
app.use(express.json());

const ALLOWED = new Set(['api.partner.com']);

// undici.request sink
app.get('/undici-req', async (req, res) => {
  const url = req.query.url as string;
  // ruleid: vygl.typescript.nestjs.undici-raw-socket-ssrf
  const r = await undici.request(url);
  res.json(await r.body.json());
});

// undici.fetch sink
app.get('/undici-fetch', async (req, res) => {
  const url = req.query.target as string;
  // ruleid: vygl.typescript.nestjs.undici-raw-socket-ssrf
  const r = await undici.fetch(url);
  res.json(await r.json());
});

// new undici.Client sink
app.post('/undici-client', async (req, res) => {
  const base = req.body.baseUrl;
  // ruleid: vygl.typescript.nestjs.undici-raw-socket-ssrf
  const client = new undici.Client(base);
  res.json({ ok: true });
});

// new undici.Pool sink
app.post('/undici-pool', async (req, res) => {
  const base = req.body.origin;
  // ruleid: vygl.typescript.nestjs.undici-raw-socket-ssrf
  const pool = new undici.Pool(base);
  res.json({ ok: true });
});

// net.connect via query param
app.get('/tcp-connect', (req, res) => {
  const host = req.query.host as string;
  const port = parseInt(req.query.port as string, 10);
  // ruleid: vygl.typescript.nestjs.undici-raw-socket-ssrf
  const sock = net.connect(host, () => { res.json({ connected: true }); sock.end(); });
});

// net.createConnection via body
app.post('/tcp-create', (req, res) => {
  const host = req.body.host;
  // ruleid: vygl.typescript.nestjs.undici-raw-socket-ssrf
  const sock = net.createConnection({ host, port: 80 }, () => { res.json({ ok: true }); sock.end(); });
});

// tls.connect via query param (positional: port, host)
app.get('/tls-connect', (req, res) => {
  const host = req.query.host as string;
  // ruleid: vygl.typescript.nestjs.undici-raw-socket-ssrf
  const sock = tls.connect(443, host, {}, () => { res.json({ ok: true }); });
});

// safe — constant URL
app.get('/undici-safe', async (_req, res) => {
  // ok: vygl.typescript.nestjs.undici-raw-socket-ssrf
  const r = await undici.request('https://api.partner.com/status');
  res.json(await r.body.json());
});

// safe — allowlist before connect
app.get('/tcp-safe', (req, res) => {
  const host = req.query.host as string;
  if (!ALLOWED.has(host)) {
    res.status(403).json({ error: 'host not allowed' });
    return;
  }
  // ok: vygl.typescript.nestjs.undici-raw-socket-ssrf
  const sock = net.connect('api.partner.com', () => { res.json({ ok: true }); sock.end(); });
});

// Mitigated: the target is validated against a scheme/host allow-list first.
function assertAllowedUrl(raw: string): string {
  const u = new URL(raw);
  if (u.protocol !== 'https:' || !ALLOWED.has(u.hostname)) {
    throw new Error('host not allowed');
  }
  return raw;
}

app.get('/undici-guarded', async (req, res) => {
  const url = assertAllowedUrl(req.query.url as string);
  // ok: vygl.typescript.nestjs.undici-raw-socket-ssrf
  const r = await undici.request(url);
  res.json(await r.body.json());
});
