import { Controller, Get, Query, Res } from '@nestjs/common';
import { Response } from 'express';

const ALLOWED_PATHS = new Set(['/dashboard', '/profile']);

@Controller('go')
export class RedirectController {
  @Get()
  go(@Query('url') url: string, @Res() res: Response) {
    // ruleid: vygl.typescript.nestjs.open-redirect
    return res.redirect(url);
  }

  @Get('legacy')
  legacy(@Query('next') next: string, @Res() res: Response) {
    // ruleid: vygl.typescript.nestjs.open-redirect
    return res.redirect(302, next);
  }

  @Get('safe')
  safe(@Query('to') to: string, @Res() res: Response) {
    const dest = ALLOWED_PATHS.has(to) ? to : '/dashboard';
    // ok: vygl.typescript.nestjs.open-redirect
    return res.redirect('/dashboard');
  }
}
