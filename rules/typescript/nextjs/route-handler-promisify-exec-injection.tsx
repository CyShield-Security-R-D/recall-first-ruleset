import { NextRequest, NextResponse } from 'next/server';
import { exec, execSync, execFile } from 'child_process';
import { promisify } from 'util';
import * as util from 'util';
import * as cp from 'child_process';

// --- searchParams source + util.promisify(exec) ---
export async function GET(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await util.promisify(exec)('ping -c1 ' + host);
  return NextResponse.json({ ok: true });
}

// --- json body + promisify(exec) destructured ---
export async function POST(request: NextRequest) {
  const { cmd } = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await promisify(exec)(cmd);
  return NextResponse.json({ ok: true });
}

// --- text body + util.promisify(execSync) ---
export async function PATCH(request: NextRequest) {
  const userCmd = await request.text();
  // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await util.promisify(execSync)(userCmd);
  return NextResponse.json({ ok: true });
}

// --- req.query pages router + util.promisify(cp.exec) ---
export async function legacyHandler(req: any, res: any) {
  const tag = req.query.tag;
  // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await util.promisify(cp.exec)('git checkout ' + tag);
  res.json({ ok: true });
}

// --- safe: promisify(execFile) with fixed binary ---
export async function safe(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  if (!/^[a-z0-9.-]+$/.test(host)) throw new Error('bad host');
  // ok: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await util.promisify(execFile)('ping', ['-c1', host]);
  return NextResponse.json({ ok: true });
}

// --- safe: constant command ---
export async function safeDiag() {
  // ok: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await util.promisify(exec)('uptime');
  return NextResponse.json({ ok: true });
}

// --- mitigated: allowlist lookup maps the request value onto a fixed command ---
const ALLOWED_COMMANDS: Record<string, string> = {
  uptime: 'uptime',
  disk: 'df -h',
};

export async function PUT(request: NextRequest) {
  const key = request.nextUrl.searchParams.get('cmd') ?? '';
  const cmd = ALLOWED_COMMANDS[key];
  if (!cmd) throw new Error('command not allowed');
  // ok: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await util.promisify(exec)(cmd);
  return NextResponse.json({ ok: true });
}
