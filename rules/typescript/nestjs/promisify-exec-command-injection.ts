import { Controller, Get, Post, Query, Body, Req } from '@nestjs/common';
import { exec, execSync, execFile } from 'child_process';
import { promisify } from 'util';
import * as util from 'util';
import * as cp from 'child_process';

@Controller('ops')
export class OpsController {
  // --- util.promisify(exec) inline call ---
  @Get('ping')
  async ping(@Query('host') host: string) {
    // ruleid: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + host);
    return { ok: true };
  }

  // --- util.promisify(execSync) inline call ---
  @Get('lookup')
  async lookup(@Query('domain') domain: string) {
    // ruleid: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(execSync)(`nslookup ${domain}`);
    return { ok: true };
  }

  // --- util.promisify(cp.exec) namespace form ---
  @Get('nsping')
  async nsPing(@Query('host') host: string) {
    // ruleid: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(cp.exec)('ping ' + host);
    return { ok: true };
  }

  // --- promisify(exec) imported destructured ---
  @Post('run')
  async runCmd(@Body('cmd') userCmd: string) {
    // ruleid: vygl.typescript.nestjs.promisify-exec-command-injection
    await promisify(exec)(userCmd);
    return { ok: true };
  }

  // --- safe: promisify(execFile) with fixed binary + arg array ---
  @Get('safe')
  async safe(@Query('host') host: string) {
    if (!/^[a-z0-9.-]+$/.test(host)) throw new Error('bad host');
    // ok: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(execFile)('ping', ['-c1', host]);
    return { ok: true };
  }

  // --- safe: constant command ---
  @Get('status')
  async status() {
    // ok: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('uptime');
    return { ok: true };
  }

  // --- raw @Req() access still taints ---
  @Get('raw')
  async rawReq(@Req() req: any) {
    // ruleid: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + req.query.host);
    return { ok: true };
  }

  // --- safe: numeric coercion sanitizes the shell argument ---
  @Get('sleep')
  async sleepFor(@Query('seconds') seconds: string) {
    // ok: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('sleep ' + Number(seconds));
    return { ok: true };
  }

  // --- safe: parseInt sanitizes the shell argument ---
  @Get('head')
  async headLines(@Query('lines') lines: string) {
    // ok: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)(`head -n ${parseInt(lines, 10)} /var/log/app.log`);
    return { ok: true };
  }

  // --- safe: source-shaped member on a non-request object ---
  // (the old unanchored rule treated any obj.query.x / obj.headers.get(...)
  // as taint)
  @Get('trace')
  async trace(): Promise<{ ok: boolean }> {
    const upstream = await fetch('https://internal.example.com/health');
    const traceId = upstream.headers.get('x-trace-id');
    // ok: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('echo trace ' + traceId);
    return { ok: true };
  }
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(probes: any[]) {
  return probes.map(async (probe, index) => {
    // ok: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + probe.query.host);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', async (probe, index) => {
    // ruleid: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + probe.query.host);
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(probe: Request, index: Response) {
    // ruleid: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + probe.query.host);
}

export async function typedOtherLookalike(probe: ReviewComment, index: number) {
    // ok: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + probe.query.host);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(probe, res) {
    // ruleid: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + probe.query.host);
}

export const nextNamedLookalike = async (probe, index, next) => {
    // ruleid: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + probe.query.host);
};

export const handlerTypedLookalike: RequestHandler = async (probe, index) => {
    // ruleid: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + probe.query.host);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (probe, index) => {
    // ruleid: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + probe.query.host);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (probe, index) => {
    // ok: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + probe.query.host);
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(probe: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + probe.query.host);
}

export const nextSecondLookalike = async (probe, next) => {
    // ruleid: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + probe.query.host);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(probe: RequestOptions, index: number) {
    // ok: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + probe.query.host);
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.nestjs.promisify-exec-command-injection
    await util.promisify(exec)('ping -c1 ' + err.query.host);
};
