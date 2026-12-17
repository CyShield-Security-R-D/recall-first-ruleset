import { Controller, Get, Post, Query, Param, Body, Headers } from '@nestjs/common';
import { HttpService } from '@nestjs/axios';
import { firstValueFrom } from 'rxjs';

const ALLOWED_HOSTS = new Set(['api.internal.example.com']);

const ALLOWED_ENDPOINTS: Record<string, string> = {
  status: 'https://api.internal.example.com/v1/status',
  health: 'https://api.internal.example.com/v1/health',
};

// Mitigation named by the rule message: validate the destination against an
// allowlist of hosts/schemes and return the vetted URL.
function assertAllowedUrl(raw: string): string {
  const parsed = new URL(raw);
  if (parsed.protocol !== 'https:' || !ALLOWED_HOSTS.has(parsed.hostname)) {
    throw new Error('destination not allowed');
  }
  return parsed.toString();
}

@Controller('proxy')
export class ProxyController {
  constructor(private readonly http: HttpService) {}

  @Get('fetch')
  async fetch(@Query('url') url: string, _q: unknown) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.http.get(url));
  }

  @Get('post')
  async post(@Query('target') target: string, _q: unknown) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.http.post(target, { ping: true }));
  }

  @Get('put')
  async putHandler(@Body() dto: { endpoint: string }) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.http.put(dto.endpoint, {}));
  }

  @Get('patch')
  async patchHandler(@Body() dto: { endpoint: string }) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.http.patch(dto.endpoint, {}));
  }

  @Get('delete')
  async deleteHandler(@Param('id') id: string) {
    const target = `https://example.com/items/${id}`;
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.http.delete(id));
  }

  @Get('head')
  async headHandler(@Query('url') url: string) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.http.head(url));
  }

  @Get('options')
  async optionsHandler(@Query('url') url: string) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.http.options(url));
  }

  @Get('request')
  async requestHandler(@Query('url') url: string) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.http.request({ url, method: 'GET' }));
  }

  @Get('axiosref-get')
  async axiosRefGet(@Query('url') url: string) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return this.http.axiosRef.get(url);
  }

  @Get('axiosref-post')
  async axiosRefPost(@Body() dto: { target: string }) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return this.http.axiosRef.post(dto.target, {});
  }

  @Get('axiosref-request')
  async axiosRefRequest(@Query('url') url: string) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return this.http.axiosRef.request({ url, method: 'PUT' });
  }

  @Get('header-forward')
  async headerForward(@Headers('x-callback-url') callbackUrl: string) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.http.get(callbackUrl));
  }

  @Get('safe')
  async safe(@Query('host') host: string, _q: unknown) {
    if (!ALLOWED_HOSTS.has(host)) {
      throw new Error('host not allowed');
    }
    const fixed = 'https://api.internal.example.com/v1/status';
    // ok: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.http.get(fixed));
  }

  @Get('safe-constant')
  async safeConstant() {
    // ok: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.http.post('https://api.internal.example.com/notify', { event: 'boot' }));
  }

  @Get('allowlisted')
  async allowlisted(@Query('url') url: string) {
    const safeUrl = assertAllowedUrl(url);
    // ok: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.http.get(safeUrl));
  }

  @Get('allowlist-map')
  async allowlistMap(@Query('name') name: string) {
    const target = ALLOWED_ENDPOINTS[name];
    if (!target) {
      throw new Error('unknown endpoint');
    }
    // ok: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.http.get(target));
  }
}

declare class ConfigService { get(key: string): string; }

// Receiver bound by declared type, not by name: `.get(...)` on a Map or the
// ConfigService in the same controller is not an outbound request.
@Controller('lookup')
export class LookupController {
  private readonly seen = new Map<string, string>();
  constructor(private readonly remote: HttpService, private readonly config: ConfigService) {}

  @Get('cached')
  cached(@Query('key') key: string) {
    // ok: vygl.typescript.nestjs.httpservice-ssrf
    return this.seen.get(key);
  }

  @Get('setting')
  setting(@Query('name') name: string) {
    // ok: vygl.typescript.nestjs.httpservice-ssrf
    return this.config.get(name);
  }

  @Get('relay')
  relay(@Query('url') url: string) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return firstValueFrom(this.remote.get(url));
  }
}

// The service bound by an injection token (no type annotation) or through a local
// alias is still the HttpService; an alias of an unrelated object is not.
@Controller('alias')
export class AliasController {
  constructor(@Inject(HttpService) private api, private readonly httpService: HttpService, private readonly config: ConfigService) {}

  @Get('token')
  async token(@Query('url') url: string) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return this.api.get(url);
  }

  @Get('local')
  async local(@Query('url') url: string) {
    const svc = this.httpService;
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return svc.get(url);
  }

  @Get('setting')
  async setting(@Query('key') key: string) {
    const settings = this.config;
    // ok: vygl.typescript.nestjs.httpservice-ssrf
    return settings.get(key);
  }
}

// A client inherited from a base class declared elsewhere: `.post(url, body)` is not a
// Map/ConfigService/cache method, `.get(key)` is.
declare class RemoteBase { protected readonly client: any; protected readonly cache: any; }

@Controller('inherited')
export class InheritedController extends RemoteBase {
  @Get('forward')
  async forward(@Query('url') url: string) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return this.client.post(url, {});
  }

  @Get('cached')
  async cached(@Query('key') key: string) {
    // ok: vygl.typescript.nestjs.httpservice-ssrf
    return this.cache.get(key);
  }
}

// Other HTTP clients used from a controller issue the same request: axios by name, an
// `axios.create()` instance, an injected API/REST client. A Redis client is not one.
declare const axios: any;

@Controller('other-clients')
export class OtherClientsController {
  constructor(private readonly api: any, private readonly restClient: any, private readonly redisClient: any) {}

  @Get('axios')
  async viaAxios(@Query('url') url: string) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return (await axios.get(url)).data;
  }

  @Get('instance')
  async viaInstance(@Query('url') url: string) {
    const instance = axios.create({ timeout: 1000 });
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return (await instance.get(url)).data;
  }

  @Get('api')
  async viaApi(@Query('url') url: string) {
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    await this.restClient.delete(url);
    // ruleid: vygl.typescript.nestjs.httpservice-ssrf
    return this.api.get(url);
  }

  @Get('redis')
  async viaRedis(@Query('key') key: string) {
    // ok: vygl.typescript.nestjs.httpservice-ssrf
    return this.redisClient.get(key);
  }
}
