import { redirect } from 'next/navigation';
import { NextRequest, NextResponse } from 'next/server';

export async function GET(request: NextRequest) {
  const next = request.nextUrl.searchParams.get('next') ?? '/';
  // ruleid: vygl.typescript.nextjs.open-redirect
  return NextResponse.redirect(next);
}

export default function Page({ searchParams }: { searchParams: { to: string } }) {
  const to = searchParams.to;
  // ruleid: vygl.typescript.nextjs.open-redirect
  redirect(to);
}

export async function legacyHandler(req: any, res: any) {
  const dest = req.query.dest;
  // ruleid: vygl.typescript.nextjs.open-redirect
  res.redirect(302, dest);
}

export async function safeGet(request: NextRequest) {
  const next = request.nextUrl.searchParams.get('next') ?? '/';
  const safe = next.startsWith('/') && !next.startsWith('//') ? next : '/';
  // ok: vygl.typescript.nextjs.open-redirect
  return NextResponse.redirect(new URL('/dashboard', request.url));
}
