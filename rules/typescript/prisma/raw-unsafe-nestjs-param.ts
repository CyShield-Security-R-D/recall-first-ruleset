import { Controller, Get, Post, Query, Param, Body } from '@nestjs/common';
import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

@Controller('reports')
export class ReportsController {
  @Get('search')
  search(@Query('term') term: string) {
    // ruleid: vygl.typescript.prisma.raw-unsafe-nestjs-param
    return prisma.$queryRawUnsafe(`SELECT * FROM reports WHERE title LIKE '%${term}%'`);
  }

  @Post('purge')
  purge(@Body('owner') owner: string) {
    // ruleid: vygl.typescript.prisma.raw-unsafe-nestjs-param
    return prisma.$executeRawUnsafe('DELETE FROM reports WHERE owner = ' + owner);
  }

  @Get(':id')
  byId(@Param('id') id: string) {
    const numericId = Number(id);
    // ok: vygl.typescript.prisma.raw-unsafe-nestjs-param
    return prisma.$queryRawUnsafe('SELECT * FROM reports WHERE id = $1', numericId);
  }
}
