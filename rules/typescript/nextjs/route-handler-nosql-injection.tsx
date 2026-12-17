import { NextRequest, NextResponse } from 'next/server';
import { getCollection } from '@/lib/mongo';

export async function POST(request: NextRequest) {
  const users = await getCollection('users');
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
  const user = await users.findOne({ username: body.username, password: body.password });
  return NextResponse.json(user);
}

export async function GET(request: NextRequest) {
  const users = await getCollection('users');
  const filter = request.nextUrl.searchParams.get('filter') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
  const found = await users.find(JSON.parse(filter)).toArray();
  return NextResponse.json(found);
}

export async function legacyHandler(req: any, res: any) {
  const users = await getCollection('users');
  // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
  const user = await users.findOne(req.body);
  res.json(user);
}

export async function safe(request: NextRequest) {
  const users = await getCollection('users');
  const body = await request.json();
  const username = String(body.username);
  // ok: vygl.typescript.nextjs.route-handler-nosql-injection
  const user = await users.findOne({ username });
  return NextResponse.json(user);
}
