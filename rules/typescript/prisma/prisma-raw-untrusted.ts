import { PrismaClient, Prisma } from '@prisma/client';
import { Request } from 'express';

const prisma = new PrismaClient();

export async function sortedUsers(req: Request, res: any) {
  const sort = req.query.sort as string;
  // ruleid: vygl.typescript.prisma.prisma-raw-untrusted
  return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
}

export async function filteredUsers(req: Request, res: any) {
  const clause = req.body.where;
  // ruleid: vygl.typescript.prisma.prisma-raw-untrusted
  const fragment = Prisma.raw(clause);
  return prisma.$queryRaw`SELECT * FROM users WHERE ${fragment}`;
}

export async function sortedSafe(req: Request, res: any) {
  const dir = req.query.dir === 'desc' ? 'DESC' : 'ASC';
  // ok: vygl.typescript.prisma.prisma-raw-untrusted
  return prisma.$queryRaw`SELECT * FROM users ORDER BY name ${Prisma.raw(dir)}`;
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.query.sort` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.prisma.prisma-raw-untrusted
  return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(cfg.query.sort)}`;
}

// Numeric coercion sanitizer regression.
export async function okNumericLimit(req: Request, res: any) {
  const n = Number(req.query.limit);
  // ok: vygl.typescript.prisma.prisma-raw-untrusted
  return prisma.$queryRaw`SELECT * FROM users LIMIT ${Prisma.raw(String(n))}`;
}
