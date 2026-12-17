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

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map(async (comment, index) => {
    const webhook = comment.query.webhook;
    // ok: vygl.typescript.nextjs.route-handler-ssrf
    await axios.post(webhook, { event: 'ping' });
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', async (comment, index) => {
    const webhook = comment.query.webhook;
    // ruleid: vygl.typescript.nextjs.route-handler-ssrf
    await axios.post(webhook, { event: 'ping' });
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const webhook = comment.query.webhook;
    // ruleid: vygl.typescript.nextjs.route-handler-ssrf
    await axios.post(webhook, { event: 'ping' });
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const webhook = comment.query.webhook;
    // ok: vygl.typescript.nextjs.route-handler-ssrf
    await axios.post(webhook, { event: 'ping' });
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const webhook = comment.query.webhook;
    // ruleid: vygl.typescript.nextjs.route-handler-ssrf
    await axios.post(webhook, { event: 'ping' });
}

export const nextNamedLookalike = async (comment, index, next) => {
    const webhook = comment.query.webhook;
    // ruleid: vygl.typescript.nextjs.route-handler-ssrf
    await axios.post(webhook, { event: 'ping' });
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const webhook = comment.query.webhook;
    // ruleid: vygl.typescript.nextjs.route-handler-ssrf
    await axios.post(webhook, { event: 'ping' });
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const webhook = comment.query.webhook;
    // ruleid: vygl.typescript.nextjs.route-handler-ssrf
    await axios.post(webhook, { event: 'ping' });
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const webhook = comment.query.webhook;
    // ok: vygl.typescript.nextjs.route-handler-ssrf
    await axios.post(webhook, { event: 'ping' });
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const webhook = comment.query.webhook;
    // ruleid: vygl.typescript.nextjs.route-handler-ssrf
    await axios.post(webhook, { event: 'ping' });
}

export const nextSecondLookalike = async (comment, next) => {
    const webhook = comment.query.webhook;
    // ruleid: vygl.typescript.nextjs.route-handler-ssrf
    await axios.post(webhook, { event: 'ping' });
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const webhook = comment.query.webhook;
    // ok: vygl.typescript.nextjs.route-handler-ssrf
    await axios.post(webhook, { event: 'ping' });
}

export const errNextLookalike = async (err, next) => {
    const webhook = err.query.webhook;
    // ok: vygl.typescript.nextjs.route-handler-ssrf
    await axios.post(webhook, { event: 'ping' });
};
