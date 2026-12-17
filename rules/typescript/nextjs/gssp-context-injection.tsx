import type { GetServerSidePropsContext } from 'next';
import { exec, execSync, spawn, execFile } from 'child_process';
import { pool } from '@/lib/db';

// --- SQL injection via gssp query ---
export async function getServerSideProps(context: GetServerSidePropsContext) {
  const slug = context.query.slug;
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  const rows = await pool.query(`SELECT * FROM posts WHERE slug = '${slug}'`);
  return { props: { rows } };
}

// --- SSRF via gssp query ---
export async function getServerSidePropsFetch(context: GetServerSidePropsContext) {
  const upstream = context.query.upstream as string;
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  const res = await fetch(upstream);
  return { props: { data: await res.json() } };
}

// --- Command injection via gssp query ---
export async function getServerSidePropsCmd(context: GetServerSidePropsContext) {
  const host = context.query.host as string;
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  exec('ping -c1 ' + host);
  return { props: {} };
}

// --- Command injection via gssp params ---
export async function getServerSidePropsCmdParam(context: GetServerSidePropsContext) {
  const script = context.params!.script as string;
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  execSync(script);
  return { props: {} };
}

// --- spawn via gssp cookies ---
export async function getServerSidePropsSpawn(context: GetServerSidePropsContext) {
  const tool = context.req.cookies['x-tool'];
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  spawn(tool!, []);
  return { props: {} };
}

// --- safe: parameterized SQL ---
export async function getStaticProps(context: any) {
  const id = context.params.id;
  // ok: vygl.typescript.nextjs.gssp-context-injection
  const rows = await pool.query('SELECT * FROM posts WHERE id = $1', [id]);
  return { props: { rows } };
}

// --- safe: outbound host checked against an explicit allowlist ---
const ALLOWED_UPSTREAMS = ['https://api.example.com/posts'];

export async function getServerSidePropsAllowlisted(context: GetServerSidePropsContext) {
  const upstream = context.query.upstream as string;
  if (ALLOWED_UPSTREAMS.includes(upstream)) {
    // ok: vygl.typescript.nextjs.gssp-context-injection
    const res = await fetch(upstream);
    return { props: { data: await res.json() } };
  }
  return { notFound: true };
}

// --- safe: child process invoked with a fixed binary and an argument array ---
export async function getServerSidePropsExecFile(context: GetServerSidePropsContext) {
  const host = context.query.host as string;
  // ok: vygl.typescript.nextjs.gssp-context-injection
  execFile('ping', ['-c1', host]);
  return { props: {} };
}

const SLUG_RE = /^[a-z0-9-]+$/;
const TITLES = new Map<string, string>();

// RegExp.exec / Map.get on context data are not command or network sinks.
export async function getServerSidePropsLookups(context: GetServerSidePropsContext) {
  const slug = context.query.slug as string;
  // ok: vygl.typescript.nextjs.gssp-context-injection
  const match = SLUG_RE.exec(slug);
  // ok: vygl.typescript.nextjs.gssp-context-injection
  const title = TITLES.get(slug);
  return { props: { ok: !!match, title: title ?? null } };
}

// child_process reached through an inline require or a dynamic import, and an HTTP
// client instance built by a library factory, are still the real sinks.
export async function getServerSidePropsIndirect(context: GetServerSidePropsContext) {
  const target = context.query.target as string;
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  require('child_process').exec(target);
  const lazy = await import('child_process');
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  lazy.spawn(target);
  const instance = axios.create({ timeout: 1000 });
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  await instance.get(target);
  const labels = new Map<string, string>();
  // ok: vygl.typescript.nextjs.gssp-context-injection
  labels.get(target);
  return { props: {} };
}

// A process module handle under a conventional name that was not imported here.
declare const subprocess: any;
declare const workerPool: any;
export async function getServerSidePropsNamedProc(context: GetServerSidePropsContext) {
  const target = context.query.target as string;
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  subprocess.spawn(target, { shell: true });
  // ok: vygl.typescript.nextjs.gssp-context-injection
  workerPool.spawn(target);
  return { props: {} };
}

// Shell libraries and project wrappers; a regex match on a template is not a command.
declare const shell: any;
declare const sshConn: any;
declare const utils: any;
export async function getServerSidePropsShell(context: GetServerSidePropsContext) {
  const target = context.query.target as string;
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  shell.exec(target);
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  sshConn.exec(target, (err: any, stream: any) => stream.end());
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  utils.exec('ping -c 1 ' + target);
  // ok: vygl.typescript.nextjs.gssp-context-injection
  SLUG_RE.exec(`${target}`);
  return { props: {} };
}

// Process-module handles under other conventional names, and a container/sandbox
// executor; a scheduler's `.fork(...)` and a matcher's `.exec(...)` are not commands.
declare const nodeCp: any;
declare const processRunner: any;
declare const sandbox: any;
declare const scheduler: any;
declare const matcher: any;
export async function getServerSidePropsOtherHandles(context: GetServerSidePropsContext) {
  const target = context.query.target as string;
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  nodeCp.exec('git log ' + target);
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  processRunner.spawn(target, { shell: true });
  // ruleid: vygl.typescript.nextjs.gssp-context-injection
  sandbox.exec(target);
  // ok: vygl.typescript.nextjs.gssp-context-injection
  scheduler.fork(target);
  // ok: vygl.typescript.nextjs.gssp-context-injection
  matcher.exec(target);
  return { props: {} };
}
