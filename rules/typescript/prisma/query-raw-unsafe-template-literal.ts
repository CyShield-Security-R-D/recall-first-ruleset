import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

export async function byName(name: string) {
  // ruleid: vygl.typescript.prisma.query-raw-unsafe-template-literal
  return prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
}

export async function byEmail(email: string) {
  // ruleid: vygl.typescript.prisma.query-raw-unsafe-template-literal
  return prisma.$executeRawUnsafe('UPDATE users SET seen = now() WHERE email = ' + email);
}

export async function byIdParam(id: number) {
  // ok: vygl.typescript.prisma.query-raw-unsafe-template-literal
  return prisma.$queryRawUnsafe('SELECT * FROM users WHERE id = $1', id);
}

export async function tagged(name: string) {
  // ok: vygl.typescript.prisma.query-raw-unsafe-template-literal
  return prisma.$queryRaw`SELECT * FROM users WHERE name = ${name}`;
}

export async function byNameParameterized(name: string) {
  // ok: vygl.typescript.prisma.query-raw-unsafe-template-literal
  return prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = $1`, name);
}

export async function byEmailParameterized(email: string) {
  // ok: vygl.typescript.prisma.query-raw-unsafe-template-literal
  return prisma.$executeRawUnsafe('UPDATE users SET seen = now() WHERE email = $1', email);
}
