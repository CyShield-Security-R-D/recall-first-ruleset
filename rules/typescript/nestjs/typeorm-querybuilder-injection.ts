import { Controller, Get, Query } from '@nestjs/common';
import { Repository } from 'typeorm';
import { User } from './user.entity';

@Controller('users')
export class SearchController {
  constructor(private readonly repo: Repository<User>) {}

  @Get('a')
  async byName(@Query('name') name: string) {
    // ruleid: vygl.typescript.nestjs.typeorm-querybuilder-injection
    return this.repo.createQueryBuilder('u').where('u.name = ' + name).getMany();
  }

  @Get('b')
  async byEmail(@Query('email') email: string) {
    // ruleid: vygl.typescript.nestjs.typeorm-querybuilder-injection
    return this.repo.createQueryBuilder('u').andWhere(`u.email = '${email}'`).getMany();
  }

  @Get('c')
  async sorted(@Query('col') col: string) {
    // ruleid: vygl.typescript.nestjs.typeorm-querybuilder-injection
    return this.repo.createQueryBuilder('u').orderBy(`u.${col}`, 'ASC').getMany();
  }

  @Get('d')
  async safe(@Query('name') name: string) {
    // ok: vygl.typescript.nestjs.typeorm-querybuilder-injection
    return this.repo.createQueryBuilder('u').where('u.name = :name', { name }).getMany();
  }
}
