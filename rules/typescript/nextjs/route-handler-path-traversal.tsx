import { NextRequest, NextResponse } from 'next/server';
import fs from 'fs';
import path from 'path';

const BASE = '/var/app/uploads';

// --- App Router: searchParams ---
export async function GET(request: NextRequest) {
  const name = request.nextUrl.searchParams.get('file') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync(name);
  return new NextResponse(data);
}

// --- App Router: request.json() body ---
export async function POST(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const full = path.join(BASE, body.path);
  return NextResponse.json({ full });
}

// --- Pages Router legacy: req.query ---
export async function legacyHandler(req: any, res: any) {
  const doc = req.query.doc;
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  fs.createReadStream(doc).pipe(res);
}

// --- writeFile via body ---
export async function PUT(request: NextRequest) {
  const body = await request.json();
  const dest = body.filename;
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  fs.writeFileSync(path.join(BASE, dest), body.content);
  return NextResponse.json({ ok: true });
}

// --- appendFile via query ---
export async function PATCH(request: NextRequest) {
  const file = request.nextUrl.searchParams.get('file') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  fs.appendFileSync(path.join(BASE, file), 'extra');
  return NextResponse.json({ ok: true });
}

// --- unlink via body ---
export async function DELETE(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  fs.unlinkSync(path.join(BASE, body.name));
  return NextResponse.json({ ok: true });
}

// --- fs.promises.stat via query ---
export async function statHandler(request: NextRequest) {
  const p = request.nextUrl.searchParams.get('path') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const info = await fs.promises.stat(path.join(BASE, p));
  return NextResponse.json(info);
}

// --- mkdir via body ---
export async function mkdirHandler(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  await fs.promises.mkdir(path.join(BASE, body.dir));
  return NextResponse.json({ ok: true });
}

// --- rm via body ---
export async function rmHandler(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  await fs.promises.rm(path.join(BASE, body.name));
  return NextResponse.json({ ok: true });
}

// --- path.resolve with body ---
export async function resolveHandler(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const resolved = path.resolve(BASE, body.file);
  return NextResponse.json({ resolved });
}

// --- legacy req.body ---
export function legacyPost(req: any, res: any) {
  const file = req.body.filename;
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  fs.readFileSync(path.join(BASE, file));
  res.json({ ok: true });
}

// --- safe: path.basename sanitizer ---
export async function safe(request: NextRequest) {
  const name = request.nextUrl.searchParams.get('file') ?? '';
  const safeName = path.basename(name);
  const safePath = path.join(BASE, safeName);
  // ok: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync(safePath);
  return new NextResponse(data);
}

// --- safe: constant path ---
export async function safeConst(request: NextRequest) {
  // ok: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync('/var/app/static/index.html');
  return new NextResponse(data);
}
