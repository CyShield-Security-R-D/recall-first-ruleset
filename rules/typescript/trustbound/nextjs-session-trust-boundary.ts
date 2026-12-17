import { NextApiRequest, NextApiResponse } from 'next';
import { NextRequest } from 'next/server';
import { getIronSession } from 'iron-session';

const sessionOptions = { password: 'secret', cookieName: 'sess' };

// iron-session: assign body fields directly into session
export async function POST(request: Request) {
  const body = await request.json();
  const session = await getIronSession(request, sessionOptions);
  // ruleid: vygl.typescript.trustbound.nextjs-session-trust-boundary
  session.userId = body.userId;
  await session.save();
  return Response.json({ ok: true });
}

// API route: assign query into session.role
export default async function handler(req: NextApiRequest, res: NextApiResponse) {
  const session = await getIronSession(req, res, sessionOptions);
  // ruleid: vygl.typescript.trustbound.nextjs-session-trust-boundary
  session.role = req.query.role as string;
  await session.save();
  res.json({ ok: true });
}

// iron-session: set user object from body
export async function loginHandler(request: Request) {
  const body = await request.json();
  const session = await getIronSession(request, sessionOptions);
  // ruleid: vygl.typescript.trustbound.nextjs-session-trust-boundary
  session.user = body.user;
  await session.save();
  return Response.json({ ok: true });
}

// Object.assign into session from body
export async function mergeHandler(request: Request) {
  const body = await request.json();
  const session = await getIronSession(request, sessionOptions);
  // ruleid: vygl.typescript.trustbound.nextjs-session-trust-boundary
  Object.assign(session, body);
  await session.save();
  return Response.json({ ok: true });
}

// searchParams into session
export async function searchHandler(request: Request) {
  const role = request.nextUrl.searchParams.get('role');
  const session = await getIronSession(request, sessionOptions);
  // ruleid: vygl.typescript.trustbound.nextjs-session-trust-boundary
  session.role = role;
  await session.save();
  return Response.json({ ok: true });
}

// Typed app-router arrow handler — anchored by the NextRequest parameter type
export const PATCH = async (request: NextRequest) => {
  const body = await request.json();
  const session = await getIronSession(request, sessionOptions);
  // ruleid: vygl.typescript.trustbound.nextjs-session-trust-boundary
  session.flags = body.flags;
  await session.save();
  return Response.json({ ok: true });
};

// Safe — constant value stored in session
export async function safeHandler(request: Request) {
  const session = await getIronSession(request, sessionOptions);
  // ok: vygl.typescript.trustbound.nextjs-session-trust-boundary
  session.authenticated = true;
  await session.save();
  return Response.json({ ok: true });
}

// Safe — schema-validated (zod) body before storing in the session
export async function validatedHandler(request: Request) {
  const data = signupSchema.parse(await request.json());
  const session = await getIronSession(request, sessionOptions);
  // ok: vygl.typescript.trustbound.nextjs-session-trust-boundary
  session.userId = data.userId;
  await session.save();
  return Response.json({ ok: true });
}

// Not a request handler: an untyped mapper over a server-built record. The old
// unanchored rule flagged this because `record.query.role` matched the
// free-metavariable source $REQ.query.$F.
export function projectRecord(record) {
  // ok: vygl.typescript.trustbound.nextjs-session-trust-boundary
  record.role = record.query.role;
}
