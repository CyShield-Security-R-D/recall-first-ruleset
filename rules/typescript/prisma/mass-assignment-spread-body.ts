import { PrismaClient } from '@prisma/client';
import { Request } from 'express';

const prisma = new PrismaClient();

export async function createUser(req: Request) {
  // ruleid: vygl.typescript.prisma.mass-assignment-spread-body
  return prisma.user.create({ data: { ...req.body } });
}

export async function updateUser(req: Request) {
  // ruleid: vygl.typescript.prisma.mass-assignment-spread-body
  return prisma.user.update({ where: { id: req.params.id }, data: req.body });
}

export async function createUserSafe(req: Request) {
  const { name, email } = req.body;
  // ok: vygl.typescript.prisma.mass-assignment-spread-body
  return prisma.user.create({ data: { name, email } });
}
