import { Controller, Get, Post, Query, Param, Body, Headers, Ip, Req } from '@nestjs/common';
import { exec, execSync, execFile, execFileSync, spawn, spawnSync, fork } from 'child_process';
import * as cp from 'child_process';

@Controller('ops')
export class OpsController {
  // --- exec / execSync sinks ---
  @Get('ping')
  ping(@Query('host') host: string) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + host);
  }

  @Get('lookup')
  lookup(@Query('domain') domain: string) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return exec(`nslookup ${domain}`);
  }

  @Get('sync')
  syncOp(@Query('cmd') cmd: string) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return execSync(cmd);
  }

  // --- spawn sink ---
  @Get('git')
  gitOp(@Query('ref') ref: string) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return spawn(ref, []);
  }

  // --- spawnSync sink ---
  @Get('check')
  checkOp(@Query('tool') tool: string) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return spawnSync(tool, []);
  }

  // --- execFile sink (tainted file path) ---
  @Get('run')
  runFile(@Body('script') script: string) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return execFile(script, []);
  }

  // --- execFileSync sink ---
  @Get('convert')
  convertFile(@Body('input') input: string) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return execFileSync(input, []);
  }

  // --- fork sink (tainted module path) ---
  @Post('worker')
  forkWorker(@Body('module') mod: string) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return fork(mod);
  }

  // --- cp.exec namespace variant ---
  @Get('nsping')
  nsPing(@Param('host') host: string) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return cp.exec('ping -c1 ' + host);
  }

  // --- Headers source ---
  @Get('header-exec')
  headerExec(@Headers('x-cmd') cmd: string) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return cp.execSync(cmd);
  }

  // --- safe: execFile with fixed binary + allowlisted arg array ---
  @Get('safe')
  safe(@Query('host') host: string) {
    if (!/^[a-z0-9.-]+$/.test(host)) throw new Error('bad host');
    // ok: vygl.typescript.nestjs.child-process-command-injection
    return execFile('ping', ['-c1', host]);
  }

  // --- safe: constant command string ---
  @Get('status')
  status() {
    // ok: vygl.typescript.nestjs.child-process-command-injection
    return execSync('uptime');
  }

  // --- raw @Req() access still taints ---
  @Get('raw')
  rawReq(@Req() req: any) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + req.query.host);
  }

  // --- safe: numeric coercion sanitizes the shell argument ---
  @Get('sleep')
  sleepFor(@Query('seconds') seconds: string) {
    // ok: vygl.typescript.nestjs.child-process-command-injection
    return exec('sleep ' + Number(seconds));
  }

  // --- safe: parseInt sanitizes the shell argument ---
  @Get('head')
  headLines(@Query('lines') lines: string) {
    // ok: vygl.typescript.nestjs.child-process-command-injection
    return execSync(`head -n ${parseInt(lines, 10)} /var/log/app.log`);
  }

  // --- safe: source-shaped member on a non-request object ---
  // (the old unanchored rule treated any obj.query/.get(...) as taint)
  @Get('tool')
  toolInfo() {
    const tool = this.settings.get('build.tool');
    // ok: vygl.typescript.nestjs.child-process-command-injection
    return execSync(tool + ' --version');
  }

  private settings!: Map<string, string>;
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(probes: any[]) {
  return probes.map((probe, index) => {
    // ok: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + probe.query.host);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (probe, index) => {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + probe.query.host);
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(probe: Request, index: Response) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + probe.query.host);
}

export async function typedOtherLookalike(probe: ReviewComment, index: number) {
    // ok: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + probe.query.host);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(probe, res) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + probe.query.host);
}

export const nextNamedLookalike = async (probe, index, next) => {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + probe.query.host);
};

export const handlerTypedLookalike: RequestHandler = async (probe, index) => {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + probe.query.host);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (probe, index) => {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + probe.query.host);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (probe, index) => {
    // ok: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + probe.query.host);
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(probe: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + probe.query.host);
}

export const nextSecondLookalike = async (probe, next) => {
    // ruleid: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + probe.query.host);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(probe: RequestOptions, index: number) {
    // ok: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + probe.query.host);
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.nestjs.child-process-command-injection
    return exec('ping -c1 ' + err.query.host);
};
