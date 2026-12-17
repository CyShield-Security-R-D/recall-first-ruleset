import { Controller, Get, Post, Body, Query, Param } from '@nestjs/common';
import { DataSource, Repository } from 'typeorm';
import { User } from './user.entity';

@Controller('users')
export class UsersController {
  constructor(
    private readonly dataSource: DataSource,
    private readonly repo: Repository<User>,
  ) {}

  @Get('search')
  async search(@Query('name') name: string) {
    // ruleid: vygl.typescript.nestjs.typeorm-query-injection
    return this.dataSource.query("SELECT * FROM users WHERE name = '" + name + "'");
  }

  @Get(':id')
  async byId(@Param('id') id: string) {
    // ruleid: vygl.typescript.nestjs.typeorm-query-injection
    return this.repo.query(`SELECT * FROM users WHERE id = ${id}`);
  }

  @Post()
  async create(@Body() body: { email: string }) {
    // ok: vygl.typescript.nestjs.typeorm-query-injection
    return this.repo.query('INSERT INTO users(email) VALUES ($1)', [body.email]);
  }

  @Get()
  async all() {
    // ok: vygl.typescript.nestjs.typeorm-query-injection
    return this.repo.query('SELECT * FROM users');
  }
}
