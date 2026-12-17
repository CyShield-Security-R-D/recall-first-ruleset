import { Module } from '@nestjs/common';
import { JwtModule } from '@nestjs/jwt';
import { PassportStrategy } from '@nestjs/passport';
import { Strategy, ExtractJwt } from 'passport-jwt';

@Module({
  imports: [
    // ruleid: vygl.typescript.nestjs.jwt-hardcoded-secret
    JwtModule.register({ secret: 'super-secret-do-not-commit', signOptions: { expiresIn: '60s' } }),
  ],
})
export class AuthModule {}

@Module({
  imports: [
    // ok: vygl.typescript.nestjs.jwt-hardcoded-secret
    JwtModule.register({ secret: process.env.JWT_SECRET, signOptions: { expiresIn: '60s' } }),
  ],
})
export class SafeAuthModule {}

export class JwtStrategy extends PassportStrategy(Strategy) {
  constructor() {
    // ruleid: vygl.typescript.nestjs.jwt-hardcoded-secret
    super({ jwtFromRequest: ExtractJwt.fromAuthHeaderAsBearerToken(), secretOrKey: 'hardcoded-key' });
  }
}

export class SafeJwtStrategy extends PassportStrategy(Strategy) {
  constructor() {
    // ok: vygl.typescript.nestjs.jwt-hardcoded-secret
    super({ jwtFromRequest: ExtractJwt.fromAuthHeaderAsBearerToken(), secretOrKey: process.env.JWT_SECRET });
  }
}
