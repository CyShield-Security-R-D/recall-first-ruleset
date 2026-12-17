// Semantic tests for vygl.typescript.nestjs.httpservice-ssrf (spec revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
import { HttpService } from "@nestjs/axios";
import { Body, Controller, Get, Param, Post, Query } from "@nestjs/common";
import { firstValueFrom } from "rxjs";

const ALLOWED_HOSTS = new Set(["news.example.org"]);

function toAllowedUrl(raw: string): string {
  return raw; // named like a validator, validates nothing
}

function allowedUrl(raw: string): string {
  const u = new URL(raw);
  if (!ALLOWED_HOSTS.has(u.hostname)) throw new Error("denied");
  return u.toString();
}

@Controller("links")
export class LinksController {
  constructor(private readonly http: HttpService) {}

  @Get("preview")
  async preview(@Query("url") url: string) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return (await firstValueFrom(this.http.get(url))).data;
  }

  @Post("hook")
  async hook(@Body() dto: { callback: string }) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return (await firstValueFrom(this.http.post(dto.callback, {}))).status;
  }

  @Get("host/:host")
  async byHost(@Param("host") host: string) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return (await this.http.axiosRef.get(`http://${host}/status`)).status;
  }

  @Get("checked")
  async checked(@Query("url") url: string) {
    // ok: vygl.typescript.nestjs.httpservice-ssrf
    return (await firstValueFrom(this.http.get(allowedUrl(url)))).data;
  }

  @Get("misleading")
  async misleading(@Query("url") url: string) {
    // todoruleid: vygl.typescript.nestjs.httpservice-ssrf
    return (await firstValueFrom(this.http.get(toAllowedUrl(url)))).data;
  }

  @Get("health")
  async health() {
    // ok: vygl.typescript.nestjs.httpservice-ssrf
    return (await firstValueFrom(this.http.get("https://api.example.org/health"))).status;
  }
}
