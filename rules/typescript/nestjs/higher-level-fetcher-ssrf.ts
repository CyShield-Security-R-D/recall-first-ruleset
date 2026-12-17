// Reading-list API: users save links; the server unfurls previews, pulls RSS
// feeds and renders page thumbnails.
import { BadRequestException, Body, Controller, Get, Post, Query, Req } from '@nestjs/common';
import type { Request } from 'express';
import Parser from 'rss-parser';
import { getLinkPreview } from 'link-preview-js';
import puppeteer from 'puppeteer';
import createMetascraper from 'metascraper';
import metascraperTitle from 'metascraper-title';
import metascraperImage from 'metascraper-image';

const FEED_HOSTS = new Set(['news.example.test', 'blog.example.test']);
const DEFAULT_FEED = 'https://news.example.test/rss.xml';
const metascraper = createMetascraper([metascraperTitle(), metascraperImage()]);

@Controller('reading-list')
export class ReadingListController {
  private readonly parser = new Parser({ timeout: 5000 });

  @Get('preview')
  async preview(@Req() req: Request) {
    // ruleid: vygl.typescript.nestjs.higher-level-fetcher-ssrf
    return getLinkPreview(req.query.link as string, { timeout: 3000 });
  }

  @Get('feed')
  async feed(@Req() request: Request) {
    const source = String(request.query.source);
    // ruleid: vygl.typescript.nestjs.higher-level-fetcher-ssrf
    const parsed = await this.parser.parseURL(source);
    return parsed.items.slice(0, 20).map((i) => ({ title: i.title, link: i.link }));
  }

  @Post('thumbnail')
  async thumbnail(@Req() req: Request) {
    const browser = await puppeteer.launch();
    const page = await browser.newPage();
    // ruleid: vygl.typescript.nestjs.higher-level-fetcher-ssrf
    await page.goto(req.body.pageUrl, { waitUntil: 'networkidle0' });
    const png = await page.screenshot({ encoding: 'base64' });
    await browser.close();
    return { png };
  }

  @Post('describe')
  async describe(@Req() req: Request) {
    const html = await fetchHtmlFromCache(req.body.cacheKey);
    // ruleid: vygl.typescript.nestjs.higher-level-fetcher-ssrf
    return metascraper({ url: req.body.link, html });
  }

  // Constant feed address.
  @Get('default-feed')
  async defaultFeed(@Req() req: Request) {
    const limit = Number(req.query.limit) || 10;
    // ok: vygl.typescript.nestjs.higher-level-fetcher-ssrf
    const parsed = await this.parser.parseURL(DEFAULT_FEED);
    return parsed.items.slice(0, limit);
  }

  // Early-exit allowlist guard before the fetch.
  @Get('feed-checked')
  async feedChecked(@Req() req: Request) {
    const source = req.query.source as string;
    if (!FEED_HOSTS.has(new URL(source).hostname)) {
      throw new BadRequestException('feed host not allowed');
    }
    // ok: vygl.typescript.nestjs.higher-level-fetcher-ssrf
    return this.parser.parseURL(source);
  }

  // Fetch only inside the allowlisted branch.
  @Get('preview-checked')
  async previewChecked(@Req() req: Request) {
    const link = req.query.link as string;
    if (FEED_HOSTS.has(new URL(link).hostname)) {
      // ok: vygl.typescript.nestjs.higher-level-fetcher-ssrf
      return getLinkPreview(link);
    }
    throw new BadRequestException('link host not allowed');
  }

  // Idiomatic NestJS parameter decorator instead of the raw request object.
  @Get('unfurl')
  async unfurl(@Query('url') url: string) {
    // todoruleid: vygl.typescript.nestjs.higher-level-fetcher-ssrf
    return getLinkPreview(url);
  }

  @Post('import-feed')
  async importFeed(@Body() body: { feedUrl: string }) {
    // todoruleid: vygl.typescript.nestjs.higher-level-fetcher-ssrf
    return this.parser.parseURL(body.feedUrl);
  }
}

async function fetchHtmlFromCache(key: string): Promise<string> {
  return `<html><head><title>${key}</title></head></html>`;
}
