import { PrismaClient, Prisma } from '@prisma/client';

const prisma = new PrismaClient();

export async function search(term: string) {
  // ruleid: vygl.typescript.prisma.query-raw-called-as-function
  return prisma.$queryRaw(`SELECT * FROM posts WHERE title LIKE '%${term}%'`);
}

export async function bump(id: string) {
  // ruleid: vygl.typescript.prisma.query-raw-called-as-function
  return prisma.$executeRaw('UPDATE posts SET views = views + 1 WHERE id = ' + id);
}

export async function searchSafe(term: string) {
  // ok: vygl.typescript.prisma.query-raw-called-as-function
  return prisma.$queryRaw`SELECT * FROM posts WHERE title LIKE ${'%' + term + '%'}`;
}

export async function bumpSafe(id: number) {
  // ok: vygl.typescript.prisma.query-raw-called-as-function
  return prisma.$executeRaw`UPDATE posts SET views = views + 1 WHERE id = ${id}`;
}

export async function searchFragment(term: string) {
  // Recommended mitigation: the query is built exclusively from parameterized
  // Prisma.sql`` fragments, so the function-call form carries no raw string.
  const where = Prisma.sql`WHERE title LIKE ${'%' + term + '%'}`;
  // ok: vygl.typescript.prisma.query-raw-called-as-function
  return prisma.$queryRaw(Prisma.sql`SELECT * FROM posts ${where}`);
}

export async function bumpFragment(id: number) {
  // ok: vygl.typescript.prisma.query-raw-called-as-function
  return prisma.$executeRaw(Prisma.sql`UPDATE posts SET views = views + 1 WHERE id = ${id}`);
}
