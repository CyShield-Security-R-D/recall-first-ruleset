import { Controller, Post, Body, Query } from '@nestjs/common';

@Controller('calc')
export class CalcController {
  @Post('eval')
  run(@Body('expr') expr: string, _meta: unknown) {
    // ruleid: vygl.typescript.nestjs.eval-on-request-input
    return eval(expr);
  }

  @Post('fn')
  build(@Body('code') code: string, _meta: unknown) {
    // ruleid: vygl.typescript.nestjs.eval-on-request-input
    const f = new Function('x', code);
    return f(1);
  }

  @Post('safe')
  safe(@Body('op') op: string, _meta: unknown) {
    const ops: Record<string, number> = { add: 1, sub: 2 };
    // ok: vygl.typescript.nestjs.eval-on-request-input
    return ops[op] ?? 0;
  }

  @Post('const')
  constEval() {
    // ok: vygl.typescript.nestjs.eval-on-request-input
    return eval('1 + 1');
  }
}
