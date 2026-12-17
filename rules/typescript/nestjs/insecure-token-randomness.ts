import { Injectable } from '@nestjs/common';
import * as crypto from 'crypto';

@Injectable()
export class TokenService {
  weakReset(): string {
    // ruleid: vygl.typescript.nestjs.insecure-token-randomness
    return Math.random().toString(36).slice(2);
  }

  weakId(): string {
    // ruleid: vygl.typescript.nestjs.insecure-token-randomness
    return Math.random().toString(16);
  }

  secureReset(): string {
    // ok: vygl.typescript.nestjs.insecure-token-randomness
    return crypto.randomBytes(32).toString('hex');
  }

  secureId(): string {
    // ok: vygl.typescript.nestjs.insecure-token-randomness
    return crypto.randomUUID();
  }
}
