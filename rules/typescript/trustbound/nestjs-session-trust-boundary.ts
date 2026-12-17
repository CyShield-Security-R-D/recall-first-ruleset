import { Controller, Post, Get, Body, Query, Param, Headers, Session } from '@nestjs/common';

interface LoginDto {
  email: string;
  password: string;
  role: string;
}

@Controller('auth')
export class AuthController {
  @Post('login')
  login(@Body() body: LoginDto, @Session() session: Record<string, any>) {
    // ruleid: vygl.typescript.trustbound.nestjs-session-trust-boundary
    session.role = body.role;
    return { ok: true };
  }

  @Post('set-user')
  setUser(@Body('userId') userId: string, @Session() session: Record<string, any>) {
    // ruleid: vygl.typescript.trustbound.nestjs-session-trust-boundary
    session.userId = userId;
    return { ok: true };
  }

  @Get('flag')
  setFlag(@Query('admin') admin: string, @Session() session: Record<string, any>) {
    // ruleid: vygl.typescript.trustbound.nestjs-session-trust-boundary
    session.isAdmin = admin;
    return { ok: true };
  }

  @Post('merge')
  merge(@Body() body: LoginDto, @Session() session: Record<string, any>) {
    // ruleid: vygl.typescript.trustbound.nestjs-session-trust-boundary
    Object.assign(session, body);
    return { ok: true };
  }

  @Post('header-tenant')
  headerTenant(@Headers('x-tenant') tenant: string, @Session() session: Record<string, any>) {
    // ruleid: vygl.typescript.trustbound.nestjs-session-trust-boundary
    session.tenantId = tenant;
    return { ok: true };
  }

  @Post('safe')
  safe(@Session() session: Record<string, any>) {
    // ok: vygl.typescript.trustbound.nestjs-session-trust-boundary
    session.authenticated = true;
    return { ok: true };
  }
}
