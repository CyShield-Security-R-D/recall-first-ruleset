import type { NextConfig } from 'next';

const badWildcard: NextConfig = {
  images: {
    remotePatterns: [
      // ruleid: vygl.typescript.nextjs.image-remote-pattern-wildcard
      { protocol: 'https', hostname: '**', pathname: '/**' },
    ],
  },
};

const badDomains: NextConfig = {
  // ruleid: vygl.typescript.nextjs.image-remote-pattern-wildcard
  images: { domains: ['cdn.example.com', '*'] },
};

const safeConfig: NextConfig = {
  images: {
    remotePatterns: [
      // ok: vygl.typescript.nextjs.image-remote-pattern-wildcard
      { protocol: 'https', hostname: 'cdn.example.com', pathname: '/images/**' },
    ],
  },
};

export default badWildcard;
export { badDomains, safeConfig };
