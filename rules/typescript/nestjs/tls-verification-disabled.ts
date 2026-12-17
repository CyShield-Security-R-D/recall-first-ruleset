import { Module } from '@nestjs/common';
import { HttpModule } from '@nestjs/axios';
import * as https from 'https';
import * as fs from 'fs';

@Module({
  imports: [
    // ruleid: vygl.typescript.nestjs.tls-verification-disabled
    HttpModule.register({ httpsAgent: new https.Agent({ rejectUnauthorized: false }) }),
  ],
})
export class InsecureHttpModule {}

@Module({
  imports: [
    // ok: vygl.typescript.nestjs.tls-verification-disabled
    HttpModule.register({ httpsAgent: new https.Agent({ ca: fs.readFileSync('/etc/ssl/private-ca.pem') }) }),
  ],
})
export class SecureHttpModule {}
