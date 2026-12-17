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

const VERSION_RE = /^v(\d+)\.(\d+)$/;

@Controller('parse')
export class ParseController {
  @Get('version')
  version(@Query('v') v: string) {
    // RegExp.prototype.exec on request data is a regex match, not a shell command.
    // ok: vygl.typescript.nestjs.shell-library-command-injection
    return VERSION_RE.exec(v);
  }
}

declare const remoteShell: any;

@Controller('remote')
export class RemoteController {
  @Get('run')
  run(@Query('tool') tool: string) {
    // A shell handle under a shell-like name that was not imported in this file.
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    return remoteShell.exec(tool);
  }
}

declare const utils: any;
declare const store: any;

@Controller('wrapper')
export class WrapperController {
  // A project wrapper under a neutral name: the command line built in place is the
  // evidence. A regex match and SQL text passed to `.exec` are not shell commands.
  @Get('ping')
  ping(@Query('host') host: string) {
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    utils.exec('ping -c 1 ' + host);
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    utils.exec(`nslookup ${host}`);
    // ok: vygl.typescript.nestjs.shell-library-command-injection
    VERSION_RE.exec(`${host}`);
    // ok: vygl.typescript.nestjs.shell-library-command-injection
    return store.exec("DELETE FROM hosts WHERE name = '" + host + "'");
  }
}

declare const sandbox: any;
declare const dockerContainer: any;
declare const matcher: any;

@Controller('sandbox')
export class SandboxController {
  // One-argument `.exec(cmd)` on a container / sandbox executor is a command whatever
  // the string looks like; on a matcher it is a regex match.
  @Get('run')
  run(@Query('cmd') cmd: string) {
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    sandbox.exec(cmd);
    // ruleid: vygl.typescript.nestjs.shell-library-command-injection
    dockerContainer.exec(cmd);
    // ok: vygl.typescript.nestjs.shell-library-command-injection
    return matcher.exec(cmd);
  }
}
