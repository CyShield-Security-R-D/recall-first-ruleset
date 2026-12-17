import { cookies, headers } from 'next/headers';
import { NextRequest, NextResponse } from 'next/server';
import { deleteAccount, updateProfile } from '@/lib/account';

export async function POST(request: NextRequest) {
  // ruleid: vygl.typescript.nextjs.route-handler-missing-csrf
  const session = cookies().get('session')?.value;
  const body = await request.json();
  await updateProfile(session, body);
  return NextResponse.json({ ok: true });
}

export async function DELETE(request: NextRequest) {
  // ruleid: vygl.typescript.nextjs.route-handler-missing-csrf
  const session = cookies().get('session')?.value;
  await deleteAccount(session);
  return NextResponse.json({ ok: true });
}

export async function PUT(request: NextRequest) {
  // ok: vygl.typescript.nextjs.route-handler-missing-csrf
  const session = cookies().get('session')?.value;
  const origin = request.headers.get('origin');
  if (origin !== 'https://app.example.com') {
    return NextResponse.json({ error: 'bad origin' }, { status: 403 });
  }
  const body = await request.json();
  await updateProfile(session, body);
  return NextResponse.json({ ok: true });
}

export async function PATCH(request: NextRequest) {
  // ok: vygl.typescript.nextjs.route-handler-missing-csrf
  const session = cookies().get('session')?.value;
  const referer = headers().get('referer');
  if (!referer?.startsWith('https://app.example.com')) {
    return NextResponse.json({ error: 'bad referer' }, { status: 403 });
  }
  await updateProfile(session, {});
  return NextResponse.json({ ok: true });
}
