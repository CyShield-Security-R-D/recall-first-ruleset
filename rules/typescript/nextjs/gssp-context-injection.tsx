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
