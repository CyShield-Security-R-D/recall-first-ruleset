import { PrismaClient, Prisma } from '@prisma/client';

const prisma = new PrismaClient();

const ALLOWED_COLUMNS = ['name', 'created_at', 'email'] as const;

export async function orderBy(column: string) {
  // ruleid: vygl.typescript.prisma.prisma-raw-string-concat
  return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(column + ' ASC')}`;
}

export async function fromTable(table: string) {
  // ruleid: vygl.typescript.prisma.prisma-raw-string-concat
  return prisma.$queryRaw`SELECT * FROM ${Prisma.raw(`"${table}"`)}`;
}

export async function orderBySafe(column: string) {
  const col = ALLOWED_COLUMNS.includes(column as any) ? column : 'name';
  // ok: vygl.typescript.prisma.prisma-raw-string-concat
  return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(col)}`;
}

function assertAllowedColumn(column: string): string {
  if (!ALLOWED_COLUMNS.includes(column as any)) {
    throw new Error('unknown column');
  }
  return column;
}

export async function orderByChecked(column: string) {
  // Mitigated: the identifier is allow-listed at the point it reaches Prisma.raw.
  // ok: vygl.typescript.prisma.prisma-raw-string-concat
  return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(assertAllowedColumn(column) + ' ASC')}`;
}

export async function fromTableChecked(table: string) {
  // ok: vygl.typescript.prisma.prisma-raw-string-concat
  return prisma.$queryRaw`SELECT * FROM ${Prisma.raw(`"${assertAllowedColumn(table)}"`)}`;
}

export async function orderByMixed(column: string, direction: string) {
  // Still vulnerable: the column is allow-listed but the sort direction is not.
  // ruleid: vygl.typescript.prisma.prisma-raw-string-concat
  return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(`${assertAllowedColumn(column)} ${direction}`)}`;
}
