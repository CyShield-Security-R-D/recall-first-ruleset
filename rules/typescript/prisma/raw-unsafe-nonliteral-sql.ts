import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

export async function runReport(reportName: string, status: string) {
  const sql = `SELECT * FROM reports WHERE name = '${reportName}'`;
  // ruleid: vygl.typescript.prisma.raw-unsafe-nonliteral-sql
  return prisma.$queryRawUnsafe(sql, status);
}

export async function execStatement(statement: string) {
  // ruleid: vygl.typescript.prisma.raw-unsafe-nonliteral-sql
  return prisma.$executeRawUnsafe(statement);
}

export async function literalSafe(id: number) {
  // ok: vygl.typescript.prisma.raw-unsafe-nonliteral-sql
  return prisma.$queryRawUnsafe('SELECT * FROM reports WHERE id = $1', id);
}
