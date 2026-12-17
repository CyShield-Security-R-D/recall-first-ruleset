import { PrismaClient } from '@prisma/client';

// ruleid: vygl.typescript.prisma.hardcoded-datasource-url
export const direct = new PrismaClient({
  datasourceUrl: 'postgresql://admin:s3cretP@ss@db.internal:5432/app',
});

export const nested = new PrismaClient({
  // ruleid: vygl.typescript.prisma.hardcoded-datasource-url
  datasources: { db: { url: 'mysql://root:rootpw@localhost:3306/app' } },
});

// ok: vygl.typescript.prisma.hardcoded-datasource-url
export const fromEnv = new PrismaClient({
  datasourceUrl: process.env.DATABASE_URL,
});
