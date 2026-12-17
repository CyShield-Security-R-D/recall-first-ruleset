import { PrismaClient, Prisma } from '@prisma/client';

const prisma = new PrismaClient();

export async function sorted(column: string) {
  // ruleid: vygl.typescript.prisma.raw-escape-hatch-in-template
  return prisma.$queryRaw`SELECT * FROM items ORDER BY ${Prisma.raw(column)}`;
}

export async function fromTable(table: string) {
  // ruleid: vygl.typescript.prisma.raw-escape-hatch-in-template
  return prisma.$executeRaw`REFRESH MATERIALIZED VIEW ${Prisma.raw(table)}`;
}

export async function valueParam(name: string) {
  // ok: vygl.typescript.prisma.raw-escape-hatch-in-template
  return prisma.$queryRaw`SELECT * FROM items WHERE name = ${name}`;
}

// Mitigated: the Prisma.raw fragment is a constant, so nothing user-controlled
// is spliced into the SQL; the value is still bound as a parameter.
export async function sortedConst(name: string) {
  // ok: vygl.typescript.prisma.raw-escape-hatch-in-template
  return prisma.$queryRaw`SELECT * FROM items WHERE name = ${name} ORDER BY ${Prisma.raw('created_at DESC')}`;
}

export async function refreshConst() {
  // ok: vygl.typescript.prisma.raw-escape-hatch-in-template
  return prisma.$executeRaw`REFRESH MATERIALIZED VIEW ${Prisma.raw('items_summary')}`;
}
