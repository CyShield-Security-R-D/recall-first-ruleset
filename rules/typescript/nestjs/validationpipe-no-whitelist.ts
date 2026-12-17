import { NestFactory } from '@nestjs/core';
import { ValidationPipe } from '@nestjs/common';
import { AppModule } from './app.module';

async function bootstrap() {
  const app = await NestFactory.create(AppModule);

  // ruleid: vygl.typescript.nestjs.validationpipe-no-whitelist
  app.useGlobalPipes(new ValidationPipe());

  // ruleid: vygl.typescript.nestjs.validationpipe-no-whitelist
  app.useGlobalPipes(new ValidationPipe({ transform: true }));

  // ok: vygl.typescript.nestjs.validationpipe-no-whitelist
  app.useGlobalPipes(new ValidationPipe({ whitelist: true, forbidNonWhitelisted: true }));

  await app.listen(3000);
}
bootstrap();
