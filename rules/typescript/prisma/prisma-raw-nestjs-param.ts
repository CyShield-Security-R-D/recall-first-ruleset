import { Controller, Get, Query, Param } from '@nestjs/common';
import { PrismaClient, Prisma } from '@prisma/client';

const prisma = new PrismaClient();

const ALLOWED_SORT_COLUMNS = ['name', 'created_at'];

@Controller('items')
export class ItemsController {
  @Get('list')
  list(@Query('sort') sort: string) {
    // ruleid: vygl.typescript.prisma.prisma-raw-nestjs-param
    return prisma.$queryRaw`SELECT * FROM items ORDER BY ${Prisma.raw(sort)}`;
  }

  @Get('group/:col')
  group(@Param('col') col: string) {
    // ruleid: vygl.typescript.prisma.prisma-raw-nestjs-param
    const fragment = Prisma.raw(col);
    return prisma.$queryRaw`SELECT ${fragment}, count(*) FROM items GROUP BY ${fragment}`;
  }

  @Get('safe')
  safe(@Query('dir') dir: string) {
    // direction is resolved to a fixed literal, never derived from the input value
    const direction = dir === 'desc' ? 'DESC' : 'ASC';
    // ok: vygl.typescript.prisma.prisma-raw-nestjs-param
    return prisma.$queryRaw`SELECT * FROM items ORDER BY name ${Prisma.raw(direction === 'DESC' ? 'DESC' : 'ASC')}`;
  }

  @Get('search')
  search(@Query('name') name: string) {
    // parameterized: interpolated straight into the tagged template, so Prisma binds it
    // ok: vygl.typescript.prisma.prisma-raw-nestjs-param
    return prisma.$queryRaw`SELECT * FROM items WHERE name = ${name}`;
  }

  @Get('sorted')
  sorted(@Query('sort') sort: string) {
    if (ALLOWED_SORT_COLUMNS.includes(sort)) {
      // ok: vygl.typescript.prisma.prisma-raw-nestjs-param
      return prisma.$queryRaw`SELECT * FROM items ORDER BY ${Prisma.raw(sort)}`;
    }
    return [];
  }

  @Get('sorted-guard/:col')
  sortedGuard(@Param('col') col: string) {
    if (!ALLOWED_SORT_COLUMNS.includes(col)) {
      throw new Error('column not allowed');
    }
    // ok: vygl.typescript.prisma.prisma-raw-nestjs-param
    return prisma.$queryRaw`SELECT * FROM items ORDER BY ${Prisma.raw(col)}`;
  }
}
