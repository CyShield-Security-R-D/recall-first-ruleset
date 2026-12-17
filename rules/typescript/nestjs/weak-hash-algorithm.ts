import { Injectable } from '@nestjs/common';
import * as crypto from 'crypto';

@Injectable()
export class HashService {
  fingerprintWeak(data: string): string {
    // ruleid: vygl.typescript.nestjs.weak-hash-algorithm
    return crypto.createHash('md5').update(data).digest('hex');
  }

  legacyTag(data: string): string {
    // ruleid: vygl.typescript.nestjs.weak-hash-algorithm
    return crypto.createHash('sha1').update(data).digest('hex');
  }

  fingerprintStrong(data: string): string {
    // ok: vygl.typescript.nestjs.weak-hash-algorithm
    return crypto.createHash('sha256').update(data).digest('hex');
  }
}
