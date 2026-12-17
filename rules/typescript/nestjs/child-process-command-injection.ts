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
