import { Controller, Get, Post, Delete, Query, Param, Body, Headers, Res } from '@nestjs/common';
import * as fs from 'fs';
import * as fsp from 'fs/promises';
import * as path from 'path';
import { Response } from 'express';

const BASE_DIR = '/srv/uploads';

@Controller('files')
export class FilesController {
  // --- readFile / readFileSync ---
  @Get('read')
  async read(@Query('name') name: string, _q: unknown) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fs.readFileSync(name, 'utf8');
  }

  @Get('readpromise')
  async readPromise(@Query('name') name: string, _q: unknown) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fsp.readFile(path.join(BASE_DIR, name));
  }

  // --- writeFile ---
  @Post('write')
  async write(@Body('filename') filename: string, @Body('data') data: string) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fs.writeFileSync(path.join(BASE_DIR, filename), data);
  }

  // --- appendFile ---
  @Post('append')
  async append(@Body('filename') filename: string, @Body('data') data: string) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fsp.appendFile(path.join(BASE_DIR, filename), data);
  }

  // --- createReadStream ---
  @Get('stream')
  async stream(@Query('file') file: string, @Res() res: Response) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    fs.createReadStream(path.join(BASE_DIR, file)).pipe(res as any);
  }

  // --- createWriteStream ---
  @Post('streamwrite')
  async streamWrite(@Body('dest') dest: string) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fs.createWriteStream(path.join(BASE_DIR, dest));
  }

  // --- unlink / rm ---
  @Delete('delete')
  async del(@Param('name') name: string) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fsp.unlink(path.join(BASE_DIR, name));
  }

  @Delete('rm')
  async rm(@Param('name') name: string) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fsp.rm(path.join(BASE_DIR, name));
  }

  // --- stat ---
  @Get('stat')
  async stat(@Query('path') p: string) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fsp.stat(path.join(BASE_DIR, p));
  }

  // --- mkdir ---
  @Post('mkdir')
  async mkdir(@Body('dir') dir: string) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fsp.mkdir(path.join(BASE_DIR, dir));
  }

  // --- rename ---
  @Post('rename')
  async rename(@Body('from') from: string, @Body('to') to: string) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fsp.rename(path.join(BASE_DIR, from), path.join(BASE_DIR, 'dest'));
  }

  // --- chmod ---
  @Post('chmod')
  async chmod(@Body('file') file: string) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fs.chmodSync(path.join(BASE_DIR, file), 0o644);
  }

  // --- res.sendFile ---
  @Get('send')
  async send(@Query('file') file: string, @Res() res: Response) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    res.sendFile(path.join(BASE_DIR, file));
  }

  // --- res.download ---
  @Get('download')
  async download(@Query('file') file: string, @Res() res: Response) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    res.download(path.join(BASE_DIR, file));
  }

  // --- @Headers source ---
  @Get('header')
  async fromHeader(@Headers('x-file-name') name: string) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fsp.readFile(path.join(BASE_DIR, name));
  }

  // --- safe: path.basename sanitizer ---
  @Get('safe')
  async safe(@Query('name') name: string, _q: unknown) {
    const resolved = path.resolve(BASE_DIR, path.basename(name));
    // ok: vygl.typescript.nestjs.path-traversal-fs
    return fs.readFileSync(resolved, 'utf8');
  }

  // --- safe: constant path ---
  @Get('static')
  async static() {
    // ok: vygl.typescript.nestjs.path-traversal-fs
    return fs.readFileSync('/srv/assets/index.html', 'utf8');
  }
}

@Controller('guarded-files')
export class GuardedFilesController {
  // --- containment guard: resolve, prefix-check against the base, exit early ---
  @Get('read')
  async read(@Query('name') name: string, _q: unknown) {
    const target = path.resolve(BASE_DIR, name);
    if (!target.startsWith(BASE_DIR + path.sep)) {
      throw new Error('outside base directory');
    }
    // ok: vygl.typescript.nestjs.path-traversal-fs
    return fs.readFileSync(target, 'utf8');
  }

  @Get('dotdot')
  async dotdot(@Query('name') name: string, _q: unknown) {
    if (name.includes('..')) throw new Error('bad name');
    // ok: vygl.typescript.nestjs.path-traversal-fs
    return fsp.readFile(path.join(BASE_DIR, name));
  }

  // A prefix test on the raw value is not containment: `uploads/../../etc/passwd`.
  @Get('raw-prefix')
  async rawPrefix(@Query('name') name: string, _q: unknown) {
    if (!name.startsWith('uploads/')) throw new Error('bad name');
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fs.readFileSync(name, 'utf8');
  }

  // Check-then-normalise: the prefix test ran on the raw value, the canonicalisation
  // came afterwards, so `uploads/../../etc/passwd` passes the test and is then resolved.
  @Get('check-then-normalise')
  async checkThenNormalise(@Query('name') name: string, _q: unknown) {
    if (!name.startsWith('uploads/')) throw new Error('bad name');
    name = path.resolve(name);
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fs.readFileSync(name, 'utf8');
  }

  // Safe twin: canonicalise first, then test the canonical path.
  @Get('normalise-then-check')
  async normaliseThenCheck(@Query('name') name: string, _q: unknown) {
    name = path.resolve(name);
    if (!name.startsWith(BASE_DIR + path.sep)) throw new Error('bad name');
    // ok: vygl.typescript.nestjs.path-traversal-fs
    return fs.readFileSync(name, 'utf8');
  }

  // Rejecting `..` does not stop an absolute path handed straight to fs.
  @Get('dotdot-absolute')
  async dotdotAbsolute(@Query('name') name: string, _q: unknown) {
    if (name.includes('..')) throw new Error('bad name');
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fs.readFileSync(name, 'utf8');
  }

  // A prefix check that does not stop the request is not a guard.
  @Get('logged-only')
  async loggedOnly(@Query('name') name: string, _q: unknown) {
    const target = path.resolve(BASE_DIR, name);
    if (!target.startsWith(BASE_DIR)) {
      console.warn('suspicious path', target);
    }
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fs.readFileSync(target, 'utf8');
  }

  // A positive prefix test (hidden-file filter) is not a containment check.
  @Get('dotfile-filter')
  async dotfileFilter(@Query('name') name: string, _q: unknown) {
    if (name.startsWith('.')) {
      throw new Error('hidden file');
    }
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fs.readFileSync(name, 'utf8');
  }

  // `.open(...)` / `.access(...)` on a non-fs receiver is not a filesystem sink.
  @Get('door')
  async door(@Query('name') name: string, _q: unknown) {
    const doors: any = {};
    // ok: vygl.typescript.nestjs.path-traversal-fs
    return doors.open(name);
  }

  // A filesystem-only method name is a sink on any receiver (injected / wrapped fs).
  @Get('wrapped-fs')
  async wrappedFs(@Query('name') name: string, _q: unknown) {
    const storage: any = this;
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return storage.readFileSync(name, 'utf8');
  }
}
