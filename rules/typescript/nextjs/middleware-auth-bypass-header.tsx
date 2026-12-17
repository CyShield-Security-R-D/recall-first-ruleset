import { NextRequest, NextResponse } from 'next/server';
import { verifySession } from '@/lib/auth';

export function middleware(request: NextRequest) {
  // ruleid: vygl.typescript.nextjs.middleware-auth-bypass-header
  if (request.headers.get('x-middleware-subrequest')) {
    return NextResponse.next();
  }
  // ruleid: vygl.typescript.nextjs.middleware-auth-bypass-header
  const role = request.headers.get('x-user-role');
  if (role === 'admin') {
    return NextResponse.next();
  }
  // ok: vygl.typescript.nextjs.middleware-auth-bypass-header
  const ct = request.headers.get('content-type');
  const session = request.cookies.get('session')?.value;
  if (!verifySession(session)) {
    return NextResponse.redirect(new URL('/login', request.url));
  }
  return NextResponse.next();
}

export const config = { matcher: ['/dashboard/:path*'] };
