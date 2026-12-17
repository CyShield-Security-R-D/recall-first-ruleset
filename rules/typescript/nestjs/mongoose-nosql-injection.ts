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
