import { NextRequest, NextResponse } from 'next/server';

const UPSTREAMS: Record<string, string> = {
  blog: 'https://blog.internal.example.com',
};

export function middleware(request: NextRequest) {
  const upstream = request.nextUrl.searchParams.get('upstream') ?? '';
  // ruleid: vygl.typescript.nextjs.response-rewrite-ssrf
  return NextResponse.rewrite(upstream);
}

export function proxy(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  // ruleid: vygl.typescript.nextjs.response-rewrite-ssrf
  return NextResponse.rewrite(new URL(`https://${host}/api`));
}

export function safeMiddleware(request: NextRequest) {
  // ok: vygl.typescript.nextjs.response-rewrite-ssrf
  return NextResponse.rewrite(new URL('/index', UPSTREAMS.blog));
}

const ALLOWED_HOSTS = ['blog.internal.example.com', 'docs.internal.example.com'];

export function allowlistedLookup(request: NextRequest) {
  const key = request.nextUrl.searchParams.get('upstream') ?? '';
  // ok: vygl.typescript.nextjs.response-rewrite-ssrf
  return NextResponse.rewrite(new URL('/index', UPSTREAMS[key]));
}

export function allowlistedCheck(request: NextRequest) {
  const raw = request.nextUrl.searchParams.get('host') ?? '';
  const host = ALLOWED_HOSTS.includes(raw) ? raw : ALLOWED_HOSTS[0];
  // ok: vygl.typescript.nextjs.response-rewrite-ssrf
  return NextResponse.rewrite(new URL(`https://${host}/api`));
}
