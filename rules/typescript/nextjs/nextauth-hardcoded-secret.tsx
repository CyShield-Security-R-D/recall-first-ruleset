import NextAuth from 'next-auth';
import Credentials from 'next-auth/providers/credentials';

export const authOptions = {
  providers: [Credentials({ name: 'creds', credentials: {}, authorize: async () => null })],
  // ruleid: vygl.typescript.nextjs.nextauth-hardcoded-secret
  secret: 'super-secret-value-1234567890',
};

export const authConfig = {
  providers: [],
  // ruleid: vygl.typescript.nextjs.nextauth-hardcoded-secret
  secret: process.env.NEXTAUTH_SECRET || 'dev-fallback-secret',
};

export const safeOptions = {
  providers: [],
  // ok: vygl.typescript.nextjs.nextauth-hardcoded-secret
  secret: process.env.NEXTAUTH_SECRET,
};

export default NextAuth(authOptions);
