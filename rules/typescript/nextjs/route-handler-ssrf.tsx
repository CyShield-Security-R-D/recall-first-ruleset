import { NextRequest, NextResponse } from 'next/server';
import axios from 'axios';
import got from 'got';
import nodeFetch from 'node-fetch';
import superagent from 'superagent';
import needle from 'needle';
import ky from 'ky';
import * as http from 'http';
import * as https from 'https';
import * as undici from 'undici';

const ALLOWED = new Set(['api.partner.com']);

// App Router: fetch sink
export async function GET(request: NextRequest) {
  const target = request.nextUrl.searchParams.get('url') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  const res = await fetch(target);
  return NextResponse.json(await res.json());
}

// App Router: axios.get sink
export async function POST(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  const res = await axios.get(body.endpoint);
  return NextResponse.json(res.data);
}

// Pages Router: axios.post sink
export async function legacyHandler(req: any, res: any) {
  const webhook = req.query.webhook;
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  await axios.post(webhook, { event: 'ping' });
  res.json({ ok: true });
}

// got variants
export async function gotHandler(request: NextRequest) {
  const target = request.nextUrl.searchParams.get('url') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  return got(target);
}

export async function gotPostHandler(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  return got.post(body.url, { json: {} });
}

// node-fetch sink
export async function nodeFetchHandler(request: NextRequest) {
  const target = request.nextUrl.searchParams.get('url') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  return nodeFetch(target);
}

// superagent sink
export async function superagentHandler(request: NextRequest) {
  const target = request.nextUrl.searchParams.get('url') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  return superagent.get(target);
}

// needle sink
export async function needleHandler(request: NextRequest) {
  const target = request.nextUrl.searchParams.get('url') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  return needle('get', target);
}

// ky sink
export async function kyHandler(request: NextRequest) {
  const target = request.nextUrl.searchParams.get('url') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  return ky.get(target);
}

// http.request sink
export async function httpRequestHandler(req: any, res: any) {
  const url = req.query.target;
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  http.request(url, (r) => r.pipe(res));
}

// https.get sink
export async function httpsGetHandler(req: any, res: any) {
  const url = req.body.url;
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  https.get(url, (r) => r.pipe(res));
}

// undici.request sink
export async function undiciHandler(request: NextRequest) {
  const target = request.nextUrl.searchParams.get('url') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  return undici.request(target);
}

// axios.patch sink via req.body
export async function patchHandler(req: any, res: any) {
  const url = req.body.endpoint;
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  await axios.patch(url, {});
  res.json({ ok: true });
}

// safe — constant URL (no taint)
export async function safeConstant() {
  // ok: vygl.typescript.nextjs.route-handler-ssrf
  const res = await fetch('https://api.partner.com/status');
  return res.json();
}

// safe — constant axios call
export async function safeAxios() {
  // ok: vygl.typescript.nextjs.route-handler-ssrf
  return axios.get('https://api.partner.com/v2/status');
}

// Mitigated: the destination host is validated against an explicit allowlist
// before the request is issued.
export async function allowlistedGet(request: NextRequest) {
  const target = request.nextUrl.searchParams.get('url') ?? '';
  if (!ALLOWED.has(new URL(target).hostname)) {
    return NextResponse.json({ error: 'host not allowed' }, { status: 400 });
  }
  // ok: vygl.typescript.nextjs.route-handler-ssrf
  const res = await fetch(target);
  return NextResponse.json(await res.json());
}
