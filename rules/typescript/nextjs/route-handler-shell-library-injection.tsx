import { NextRequest, NextResponse } from 'next/server';
import shell from 'shelljs';
import { execa, execaCommand } from 'execa';
import crossSpawn from 'cross-spawn';
import cmd from 'node-cmd';
import open from 'open';
import sudo from 'sudo-prompt';

// --- shelljs.exec with searchParams source ---
export async function GET(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  shell.exec('ping -c1 ' + host);
  return NextResponse.json({ ok: true });
}

// --- shelljs.exec with json body ---
export async function POST(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  shell.exec(body.cmd, { async: true });
  return NextResponse.json({ ok: true });
}

// --- execa with formData ---
export async function PUT(request: NextRequest) {
  const form = await request.formData();
  const file = form.get('file') as string;
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  await execa(file, []);
  return NextResponse.json({ ok: true });
}

// --- execaCommand with text body ---
export async function PATCH(request: NextRequest) {
  const userCmd = await request.text();
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  await execaCommand(userCmd);
  return NextResponse.json({ ok: true });
}

// --- cross-spawn with header source ---
export async function DELETE(request: NextRequest) {
  const tool = request.headers.get('x-tool') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  crossSpawn(tool, []);
  return NextResponse.json({ ok: true });
}

// --- node-cmd.run ---
export async function cmdRun(request: NextRequest) {
  const script = request.nextUrl.searchParams.get('script') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  cmd.run(script);
  return NextResponse.json({ ok: true });
}

// --- node-cmd.get ---
export async function cmdGet(request: NextRequest) {
  const script = request.nextUrl.searchParams.get('script') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  cmd.get(script, (err: any, data: any) => {});
  return NextResponse.json({ ok: true });
}

// --- open/opn ---
export async function openUrl(request: NextRequest) {
  const url = (await request.json()).url;
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  await open(url);
  return NextResponse.json({ ok: true });
}

// --- sudo-prompt.exec ---
export async function sudoRun(request: NextRequest) {
  const userCmd = (await request.json()).cmd;
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  sudo.exec(userCmd, { name: 'App' }, (err: any) => {});
  return NextResponse.json({ ok: true });
}

// --- ssh2 remote exec ---
export async function sshExec(request: NextRequest) {
  const userCmd = request.nextUrl.searchParams.get('cmd') ?? '';
  const conn: any = {};
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  conn.exec(userCmd, (err: any, stream: any) => {});
  return NextResponse.json({ ok: true });
}

// --- pages router: req.query ---
export async function legacyHandler(req: any, res: any) {
  const tag = req.query.tag;
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  shell.exec('git tag ' + tag);
  res.json({ ok: true });
}

// --- safe: constant shell.exec ---
export async function safeShell() {
  // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
  shell.exec('uptime');
  return NextResponse.json({ ok: true });
}

// --- safe: constant execa ---
export async function safeExeca() {
  // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
  await execa('git', ['status']);
  return NextResponse.json({ ok: true });
}

// Mitigation named by the message: validate input against a strict allowlist
// and never build the command string out of request data.
const ALLOWED_COMMANDS: Record<string, string> = {
  uptime: 'uptime',
  disk: 'df -h',
};
const ALLOWED_BINARIES = new Set(['git', 'ls']);

function assertAllowedBinary(raw: string): string {
  if (!ALLOWED_BINARIES.has(raw)) {
    throw new Error('binary not allowed');
  }
  return raw;
}

// safe — request data only selects a key; the command itself is a constant
export async function allowlistedTool(request: NextRequest) {
  const command = ALLOWED_COMMANDS[request.nextUrl.searchParams.get('tool') ?? ''];
  if (!command) return NextResponse.json({ error: 'unknown tool' }, { status: 400 });
  // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
  shell.exec(command);
  return NextResponse.json({ ok: true });
}

// safe — value checked against a strict allowlist before it is executed
export async function validatedBinary(request: NextRequest) {
  const bin = assertAllowedBinary(await request.text());
  // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
  await execa(bin, []);
  return NextResponse.json({ ok: true });
}
