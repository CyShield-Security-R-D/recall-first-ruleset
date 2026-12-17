import { PrismaClient } from '@prisma/client';
import { Request, Response } from 'express';

const prisma = new PrismaClient();

export async function searchUsers(req: Request, res: Response) {
  const name = req.query.name;
  // ruleid: vygl.typescript.prisma.query-raw-unsafe-injection
  const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
  res.json(rows);
}

export async function deleteUser(req: Request, res: Response) {
  const id = req.body.id;
  // ruleid: vygl.typescript.prisma.query-raw-unsafe-injection
  await prisma.$executeRawUnsafe('DELETE FROM users WHERE id = ' + id);
  res.sendStatus(204);
}

export async function lookupById(req: Request, res: Response) {
  const id = Number(req.params.id);
  // ok: vygl.typescript.prisma.query-raw-unsafe-injection
  const rows = await prisma.$queryRawUnsafe('SELECT * FROM users WHERE id = $1', id);
  res.json(rows);
}

export async function listAll(_req: Request, res: Response) {
  // ok: vygl.typescript.prisma.query-raw-unsafe-injection
  const rows = await prisma.$queryRawUnsafe('SELECT * FROM users');
  res.json(rows);
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.query.region` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.prisma.query-raw-unsafe-injection
  return prisma.$queryRawUnsafe(`SELECT * FROM users WHERE region = '${cfg.query.region}'`);
}
