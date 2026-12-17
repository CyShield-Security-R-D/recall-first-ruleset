export function stripeClient() {
  // ruleid: vygl.typescript.nextjs.secret-in-next-public-env
  const key = process.env.NEXT_PUBLIC_STRIPE_SECRET_KEY;
  return key;
}

export function apiToken() {
  // ruleid: vygl.typescript.nextjs.secret-in-next-public-env
  const token = process.env['NEXT_PUBLIC_API_TOKEN'];
  return token;
}

export function dbPassword() {
  // ruleid: vygl.typescript.nextjs.secret-in-next-public-env
  return process.env.NEXT_PUBLIC_DB_PASSWORD;
}

export function publishableKey() {
  // ok: vygl.typescript.nextjs.secret-in-next-public-env
  return process.env.NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY;
}

export function serverSecret() {
  // ok: vygl.typescript.nextjs.secret-in-next-public-env
  return process.env.STRIPE_SECRET_KEY;
}

export function publicBaseUrl() {
  // ok: vygl.typescript.nextjs.secret-in-next-public-env
  return process.env.NEXT_PUBLIC_BASE_URL;
}
