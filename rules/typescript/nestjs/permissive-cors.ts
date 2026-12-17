// Bootstrap code for the three HTTP entry points of a volunteer-rota service.
import { NestFactory } from '@nestjs/core';
import { INestApplication, Logger } from '@nestjs/common';
import { RotaApiModule } from './rota-api.module';
import { AdminModule } from './admin.module';
import { WidgetModule } from './widget.module';

const TRUSTED_ORIGINS = ['https://rota.example.test', 'https://admin.rota.example.test'];

export async function bootstrapRotaApi(): Promise<INestApplication> {
  const app = await NestFactory.create(RotaApiModule);
  // Reflect any Origin and let the browser send the session cookie along.
  // ruleid: vygl.typescript.nestjs.permissive-cors
  app.enableCors({ origin: true, credentials: true, methods: ['GET', 'POST', 'PATCH'] });
  await app.listen(3000);
  return app;
}

export async function bootstrapAdmin(): Promise<INestApplication> {
  const admin = await NestFactory.create(AdminModule);
  // ruleid: vygl.typescript.nestjs.permissive-cors
  admin.enableCors({
    credentials: true,
    maxAge: 600,
    origin: true,
  });
  await admin.listen(3001);
  return admin;
}

export async function bootstrapWidget(): Promise<INestApplication> {
  const widget = await NestFactory.create(WidgetModule);
  // ruleid: vygl.typescript.nestjs.permissive-cors
  widget.enableCors({ origin: '*', allowedHeaders: ['Content-Type', 'Authorization'] });
  await widget.listen(3002);
  return widget;
}

export async function bootstrapRotaApiFixed(): Promise<INestApplication> {
  const app = await NestFactory.create(RotaApiModule);
  // ok: vygl.typescript.nestjs.permissive-cors
  app.enableCors({ origin: TRUSTED_ORIGINS, credentials: true });
  await app.listen(3000);
  return app;
}

export async function bootstrapAdminFixed(): Promise<INestApplication> {
  const admin = await NestFactory.create(AdminModule);
  // ok: vygl.typescript.nestjs.permissive-cors
  admin.enableCors({
    origin: (origin: string | undefined, done: (err: Error | null, allow?: boolean) => void) => {
      done(null, origin === undefined || TRUSTED_ORIGINS.includes(origin));
    },
    credentials: true,
  });
  await admin.listen(3001);
  return admin;
}

export async function bootstrapWidgetFixed(): Promise<INestApplication> {
  const widget = await NestFactory.create(WidgetModule);
  // Reflects the origin but never allows credentials: anonymous reads only.
  // ok: vygl.typescript.nestjs.permissive-cors
  widget.enableCors({ origin: true, methods: ['GET'] });
  await widget.listen(3002);
  return widget;
}

export async function bootstrapPreview(): Promise<INestApplication> {
  // CORS options passed through the factory instead of enableCors().
  // todoruleid: vygl.typescript.nestjs.permissive-cors
  const app = await NestFactory.create(RotaApiModule, { cors: { origin: true, credentials: true } });
  await app.listen(3003);
  return app;
}

export async function bootstrapLegacy(): Promise<INestApplication> {
  const app = await NestFactory.create(RotaApiModule);
  // No options at all: the underlying cors middleware defaults to origin "*".
  // todoruleid: vygl.typescript.nestjs.permissive-cors
  app.enableCors();
  new Logger('bootstrap').warn('legacy entry point started');
  await app.listen(3004);
  return app;
}
