import { NextRequest, NextResponse } from 'next/server';
import { exec, execFile, execSync, execFileSync, spawn, spawnSync, fork } from 'child_process';
import * as cp from 'child_process';

// --- App Router: GET with searchParams ---
export async function GET(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  exec(`ping -c 1 ${host}`, (err, out) => {});
  return NextResponse.json({ ok: true });
}

// --- App Router: POST with json body ---
export async function POST(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  const out = execSync('convert ' + body.file + ' out.png');
  return NextResponse.json({ out: out.toString() });
}

// --- App Router: formData source ---
export async function PUT(request: NextRequest) {
  const form = await request.formData();
  const script = form.get('script') as string;
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  execFile(script, []);
  return NextResponse.json({ ok: true });
}

// --- App Router: text() source ---
export async function PATCH(request: NextRequest) {
  const cmd = await request.text();
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  execSync(cmd);
  return NextResponse.json({ ok: true });
}

// --- App Router: headers source ---
export async function DELETE(request: NextRequest) {
  const tool = request.headers.get('x-tool') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  spawn(tool, []);
  return NextResponse.json({ ok: true });
}

// --- Pages Router: req.query ---
export async function legacyHandler(req: any, res: any) {
  const tag = req.query.tag;
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  exec('git checkout ' + tag);
  res.json({ ok: true });
}

// --- Pages Router: req.body ---
export async function legacyPost(req: any, res: any) {
  const file = req.body.file;
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  execFileSync(file, []);
  res.json({ ok: true });
}

// --- spawnSync variant ---
export async function spawnSyncHandler(request: NextRequest) {
  const tool = request.nextUrl.searchParams.get('tool') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  spawnSync(tool, []);
  return NextResponse.json({ ok: true });
}

// --- fork variant ---
export async function forkHandler(request: NextRequest) {
  const mod = (await request.json()).module;
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  fork(mod);
  return NextResponse.json({ ok: true });
}

// --- cp namespace ---
export async function nsHandler(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  cp.execSync('nslookup ' + host);
  return NextResponse.json({ ok: true });
}

// --- safe: execFile with allowlisted static binary + arg array ---
export async function safe(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  if (!/^[a-z0-9.-]+$/.test(host)) throw new Error('bad host');
  // ok: vygl.typescript.nextjs.route-handler-command-injection
  execFile('ping', ['-c', '1', host]);
  return NextResponse.json({ ok: true });
}

// --- safe: constant command ---
export async function safeDiag() {
  // ok: vygl.typescript.nextjs.route-handler-command-injection
  execSync('uptime');
  return NextResponse.json({ ok: true });
}
