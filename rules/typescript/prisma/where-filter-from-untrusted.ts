import { PrismaClient } from '@prisma/client';
import { Request } from 'express';

const prisma = new PrismaClient();

export async function listUsers(req: Request) {
  const filter = req.query.filter;
  // ruleid: vygl.typescript.prisma.where-filter-from-untrusted
  return prisma.user.findMany({ where: filter as any });
}

export async function findOne(req: Request) {
  // ruleid: vygl.typescript.prisma.where-filter-from-untrusted
  return prisma.user.findFirst({ where: req.body });
}

export async function listSafe(req: Request) {
  const status = String(req.query.status);
  // ok: vygl.typescript.prisma.where-filter-from-untrusted
  return prisma.user.findMany({ where: { status } });
}
