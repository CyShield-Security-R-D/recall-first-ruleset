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
