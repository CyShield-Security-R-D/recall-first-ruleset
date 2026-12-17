// Semantic tests for vygl.typescript.nestjs.path-traversal-fs (spec revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
import { Controller, Get, Param, Query, Res } from "@nestjs/common";
import * as fs from "fs";
import { basename, join } from "path";

const BASE = "/srv/app/files";

@Controller("files")
export class FilesController {
  @Get(":name")
  read(@Param("name") name: string) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return fs.readFileSync(join(BASE, name), "utf8");
  }

  @Get("download/:name")
  download(@Param("name") name: string, @Res() res: any) {
    // ruleid: vygl.typescript.nestjs.path-traversal-fs
    return res.sendFile(join(BASE, name));
  }

  @Get("dir/:dir")
  inDir(@Param("dir") dir: string, @Query("f") f: string, @Res() res: any) {
    // todoruleid: vygl.typescript.nestjs.path-traversal-fs
    return res.sendFile(join(BASE, dir, f));
  }

  @Get("safe/:name")
  safe(@Param("name") name: string) {
    // ok: vygl.typescript.nestjs.path-traversal-fs
    return fs.readFileSync(join(BASE, basename(name)), "utf8");
  }

  @Get("root/:name")
  rooted(@Param("name") name: string, @Res() res: any) {
    // todook: vygl.typescript.nestjs.path-traversal-fs
    return res.sendFile(name, { root: BASE });
  }
}
