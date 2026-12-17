import { cookies } from 'next/headers';
import { NextResponse } from 'next/server';

export async function loginAction(token: string) {
  // ruleid: vygl.typescript.nextjs.insecure-cookie-flags
  cookies().set('session', token, { httpOnly: false, path: '/' });
}

export function setViaResponse(token: string) {
  const res = NextResponse.json({ ok: true });
  // ruleid: vygl.typescript.nextjs.insecure-cookie-flags
  res.cookies.set('session', token, { secure: false, httpOnly: true });
  return res;
}

export async function crossSite(token: string) {
  // ruleid: vygl.typescript.nextjs.insecure-cookie-flags
  cookies().set({ name: 'session', value: token, sameSite: 'none', httpOnly: true });
}

export async function secureLogin(token: string) {
  // ok: vygl.typescript.nextjs.insecure-cookie-flags
  cookies().set('session', token, { httpOnly: true, secure: true, sameSite: 'lax', path: '/' });
}
