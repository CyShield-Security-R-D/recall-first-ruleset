import { Controller, Get, Post, Query, Param, Body, Headers, BadRequestException } from '@nestjs/common';

const ALLOWED_TOOLS = ['ls', 'uptime'];
import shell from 'shelljs';
import { execa, execaCommand } from 'execa';
import crossSpawn from 'cross-spawn';
import cmd from 'node-cmd';
import open from 'open';
import sudo from 'sudo-prompt';

@Controller('ops')
export class OpsController {
  // --- shelljs.exec sink ---
  @Get('shell-exec')
  shellExec(@Query('host') host: string) {
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    return shell.exec('ping -c1 ' + host);
  }

  // --- shelljs async ---
  @Get('shell-async')
  shellAsync(@Query('cmd') userCmd: string) {
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    return shell.exec(userCmd, { async: true });
  }

  // --- execa sink ---
  @Post('execa-run')
  async execaRun(@Body('file') file: string) {
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    return execa(file, []);
  }

  // --- execaCommand (command string with shell semantics) ---
  @Get('execa-cmd')
  async execaCmd(@Query('cmd') userCmd: string) {
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    return execaCommand(userCmd);
  }

  // --- cross-spawn sink ---
  @Get('cross-spawn')
  crossSpawnOp(@Query('tool') tool: string) {
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    return crossSpawn(tool, []);
  }

  // --- cross-spawn.spawn variant ---
  @Get('cross-spawn2')
  crossSpawn2(@Query('tool') tool: string) {
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    return crossSpawn.spawn(tool, []);
  }

  // --- node-cmd.run sink ---
  @Get('cmd-run')
  cmdRun(@Query('script') script: string) {
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    cmd.run(script);
    return { ok: true };
  }

  // --- node-cmd.get sink ---
  @Get('cmd-get')
  cmdGet(@Query('script') script: string) {
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    cmd.get(script, (err: any, data: any) => {});
    return { ok: true };
  }

  // --- open/opn sink ---
  @Get('open-url')
  openUrl(@Query('url') url: string) {
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    return open(url);
  }

  // --- sudo-prompt.exec sink ---
  @Post('sudo-run')
  sudoRun(@Body('cmd') userCmd: string) {
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    sudo.exec(userCmd, { name: 'App' }, (err: any) => {});
    return { ok: true };
  }

  // --- ssh2.exec (remote command injection) ---
  @Get('ssh-cmd')
  sshCmd(@Query('cmd') userCmd: string) {
    const conn: any = {};
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    conn.exec(userCmd, (err: any, stream: any) => {});
    return { ok: true };
  }

  // --- safe: constant command string ---
  @Get('safe-shell')
  safeShell() {
    // ok: vygl.typescript.nestjs.shell-library-command-injection
    return shell.exec('ls /tmp');
  }

  // --- safe: fully constant execa call ---
  @Get('safe-execa')
  async safeExeca() {
    // ok: vygl.typescript.nestjs.shell-library-command-injection
    return execa('git', ['status']);
  }

  // --- safe: benign .get()/.exec() on internal objects (regression: strapi
  // entity-manager db.metadata.get / queryBuilder.execute previously FP'd via
  // the unanchored $REQ.get(...) source and $EXECA free-metavariable sink) ---
  @Get('safe-orm')
  async safeOrm(@Query('uid') uid: string) {
    const db: any = {};
    // ok: vygl.typescript.nestjs.shell-library-command-injection
    const metadata = db.metadata.get(uid);
    // ok: vygl.typescript.nestjs.shell-library-command-injection
    const res = await this.createQueryBuilder(metadata).insert({}).execute();
    return res;
  }

  // --- safe: value checked against a strict allowlist before it is executed ---
  @Get('allowlist-guard')
  async allowlistGuard(@Query('tool') tool: string) {
    if (ALLOWED_TOOLS.includes(tool)) {
      // ok: vygl.typescript.nestjs.shell-library-command-injection
      return execa(tool, []);
    }
    return { ok: false };
  }

  // --- safe: allowlist rejection guard before the shell call ---
  @Get('allowlist-reject')
  async allowlistReject(@Query('tool') tool: string) {
    if (!ALLOWED_TOOLS.includes(tool)) {
      throw new BadRequestException('tool not allowed');
    }
    // ok: vygl.typescript.nestjs.shell-library-command-injection
    return execaCommand(tool);
  }

  createQueryBuilder(_m: any): any {
    return { insert: (_d: any) => ({ execute: async () => [] }) };
  }
}
