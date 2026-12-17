import express from 'express';
import axios from 'axios';
import got from 'got';
import nodeFetch from 'node-fetch';
import superagent from 'superagent';
import needle from 'needle';
import ky from 'ky';
import request from 'request';
import * as http from 'http';
import * as https from 'https';
import * as undici from 'undici';
import httpProxy from 'http-proxy';
import { createProxyMiddleware } from 'http-proxy-middleware';

const app = express();
app.use(express.json());

const ALLOWED_HOSTS = new Set(['api.partner.com', 'cdn.example.com']);

// fetch sink
app.get('/fetch', async (req, res) => {
  const url = req.query.url as string;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  const r = await fetch(url);
  res.json(await r.json());
});

// axios.get sink
app.get('/proxy-get', async (req, res) => {
  const url = req.query.target as string;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  const r = await axios.get(url);
  res.json(r.data);
});

// axios.post via req.body
app.post('/webhook-forward', async (req, res) => {
  const url = req.body.callbackUrl;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  await axios.post(url, { event: 'ping' });
  res.json({ ok: true });
});

// axios.put via req.params
app.put('/resource/:id', async (req, res) => {
  const url = req.params.id;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  await axios.put(url, req.body);
  res.json({ ok: true });
});

// got sink
app.get('/got-proxy', async (req, res) => {
  const url = req.query.url as string;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  const r = await got(url);
  res.send(r.body);
});

// got.post sink
app.post('/got-post', async (req, res) => {
  const url = req.body.target;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  const r = await got.post(url, { json: {} });
  res.send(r.body);
});

// node-fetch sink
app.get('/node-fetch', async (req, res) => {
  const url = req.query.src as string;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  const r = await nodeFetch(url);
  res.json(await r.json());
});

// superagent sink
app.get('/superagent', async (req, res) => {
  const url = req.query.url as string;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  const r = await superagent.get(url);
  res.json(r.body);
});

// needle sink
app.get('/needle', async (req, res) => {
  const url = req.query.url as string;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  needle('get', url).pipe(res);
});

// ky sink
app.get('/ky', async (req, res) => {
  const url = req.query.url as string;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  const r = await ky.get(url).json();
  res.json(r);
});

// legacy request sink
app.get('/legacy', (req, res) => {
  const url = req.query.url as string;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  request(url).pipe(res);
});

// http.request sink
app.get('/http-core', (req, res) => {
  const url = req.query.url as string;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  http.request(url, (r) => r.pipe(res)).end();
});

// https.get sink
app.get('/https-core', (req, res) => {
  const url = req.query.url as string;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  https.get(url, (r) => r.pipe(res));
});

// undici.request sink
app.get('/undici', async (req, res) => {
  const url = req.query.url as string;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  const r = await undici.request(url);
  res.json(await r.body.json());
});

// undici.Client sink
app.get('/undici-client', async (req, res) => {
  const url = req.query.baseUrl as string;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  const client = new undici.Client(url);
  res.json({ ok: true });
});

// http-proxy-middleware sink
app.use('/proxy', (req, res, next) => {
  const target = req.query.target as string;
  // ruleid: vygl.typescript.nestjs.node-http-ssrf
  const proxy = createProxyMiddleware({ target, changeOrigin: true });
  proxy(req, res, next);
});

// safe — constant URL, no tainted variable in scope
async function healthCheck() {
  // ok: vygl.typescript.nestjs.node-http-ssrf
  const r = await fetch('https://api.partner.com/status');
  return r.json();
}

// safe — constant axios call, no taint in scope
async function getStatus() {
  // ok: vygl.typescript.nestjs.node-http-ssrf
  return axios.get('https://api.partner.com/health');
}

// Mitigation named by the message: validate the destination against an
// allowlist of permitted hosts and schemes before issuing the request.
const ALLOWED_ENDPOINTS: Record<string, string> = {
  partner: 'https://api.partner.com/status',
  cdn: 'https://cdn.example.com/manifest.json',
};

function assertAllowedUrl(raw: string): string {
  const u = new URL(raw);
  if (u.protocol !== 'https:' || !ALLOWED_HOSTS.has(u.hostname)) {
    throw new Error('destination host is not allowed');
  }
  return u.toString();
}

// safe — destination validated against the host allowlist before the request
app.get('/fetch-allowlisted', async (req, res) => {
  const safeUrl = assertAllowedUrl(req.query.url as string);
  // ok: vygl.typescript.nestjs.node-http-ssrf
  const r = await fetch(safeUrl);
  res.json(await r.json());
});

// safe — request data only selects a key; the URL itself is a constant
app.get('/axios-allowlisted', async (req, res) => {
  const target = ALLOWED_ENDPOINTS[req.query.name as string];
  if (!target) return res.status(400).json({ error: 'unknown endpoint' });
  // ok: vygl.typescript.nestjs.node-http-ssrf
  const r = await axios.get(target);
  res.json(r.data);
});
