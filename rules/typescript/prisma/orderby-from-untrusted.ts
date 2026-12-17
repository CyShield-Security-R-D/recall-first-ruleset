import { PrismaClient } from '@prisma/client';
import { Request } from 'express';

const prisma = new PrismaClient();

const SORT_COLUMNS: Record<string, 'asc' | 'desc'> = {
  name: 'asc',
  createdAt: 'desc',
};

export async function listPosts(req: Request) {
  const sort = req.query.sort;
  // ruleid: vygl.typescript.prisma.orderby-from-untrusted
  return prisma.post.findMany({ orderBy: sort as any });
}

export async function topPost(req: Request) {
  // ruleid: vygl.typescript.prisma.orderby-from-untrusted
  return prisma.post.findFirst({ orderBy: req.body.order });
}

export async function listSafe(req: Request) {
  const key = String(req.query.sort);
  const orderBy = key in SORT_COLUMNS ? { [key]: SORT_COLUMNS[key] } : { createdAt: 'desc' as const };
  // ok: vygl.typescript.prisma.orderby-from-untrusted
  return prisma.post.findMany({ orderBy });
}
