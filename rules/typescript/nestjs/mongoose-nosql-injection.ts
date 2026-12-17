import { Controller, Post, Body } from '@nestjs/common';
import { Model } from 'mongoose';
import { User } from './user.schema';

@Controller('auth')
export class AuthController {
  constructor(private readonly userModel: Model<User>) {}

  @Post('login')
  login(@Body() body: { username: string; password: string }, _q: unknown) {
    // ruleid: vygl.typescript.nestjs.mongoose-nosql-injection
    return this.userModel.findOne({ username: body.username, password: body.password });
  }

  @Post('login-safe')
  loginSafe(@Body() body: { username: string }, _q: unknown) {
    // ok: vygl.typescript.nestjs.mongoose-nosql-injection
    return this.userModel.findOne({ username: String(body.username) });
  }
}

declare const ROLES: { name: string }[];

@Controller('roles')
export class RoleController {
  @Post('lookup')
  lookup(@Body() body: { name: string }, _q: unknown) {
    // Array.prototype.find with a predicate reading request data is not a Mongo filter.
    // ok: vygl.typescript.nestjs.mongoose-nosql-injection
    return ROLES.find((role) => role.name === body.name);
  }
}
