import { HttpAdapterHost, NestFactory } from '@nestjs/core';
import { Controller, Get, Header } from '@nestjs/common';
import { BookingModule } from './booking.module';

@Controller('availability')
export class AvailabilityController {
  @Get('slots')
  // ruleid: vygl.typescript.nestjs.cors-wildcard-origin
  @Header('access-control-allow-origin', '*')
  listOpenSlots(): string[] {
    return this.slotsFor(new Date());
  }

  @Get('calendar')
  // ok: vygl.typescript.nestjs.cors-wildcard-origin
  @Header('Access-Control-Allow-Origin', 'https://calendar.example.org')
  calendarFeed(): string {
    return this.renderIcs();
  }

  @Get('embed')
  // ruleid: vygl.typescript.nestjs.cors-wildcard-origin
  @Header("Access-Control-Allow-Origin", "*")
  embedWidget(): string {
    return this.renderWidget();
  }
}

export async function startPublicApi(): Promise<void> {
  // ruleid: vygl.typescript.nestjs.cors-wildcard-origin
  const api = await NestFactory.create(BookingModule, { cors: true, bufferLogs: true });
  // ruleid: vygl.typescript.nestjs.cors-wildcard-origin
  api.enableCors();
  await api.listen(3000);
}

export async function startWidgetApi(): Promise<void> {
  // ruleid: vygl.typescript.nestjs.cors-wildcard-origin
  const api = await NestFactory.create(BookingModule, { cors: { origin: '*', methods: ['GET'] } });
  // ruleid: vygl.typescript.nestjs.cors-wildcard-origin
  api.enableCors({ credentials: false, origin: '*' });
  await api.listen(3001);
}

export async function startPartnerApi(): Promise<void> {
  // ok: vygl.typescript.nestjs.cors-wildcard-origin
  const api = await NestFactory.create(BookingModule, { cors: { origin: ['https://partners.example.org'] } });
  // ok: vygl.typescript.nestjs.cors-wildcard-origin
  api.enableCors({ origin: /\.example\.org$/, credentials: true });
  // ok: vygl.typescript.nestjs.cors-wildcard-origin
  api.enableShutdownHooks();
  await api.listen(3002);
}
