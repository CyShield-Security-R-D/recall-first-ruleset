import { NextRequest, NextResponse } from 'next/server';
import vm from 'vm';

export async function GET(request: NextRequest) {
  const expr = request.nextUrl.searchParams.get('expr') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-code-injection
  const result = eval(expr);
  return NextResponse.json({ result });
}

export async function POST(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-code-injection
  const fn = new Function('ctx', body.code);
  return NextResponse.json({ out: fn({}) });
}

export async function PUT(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-code-injection
  const out = vm.runInNewContext(body.script, {});
  return NextResponse.json({ out });
}

export async function safe(request: NextRequest) {
  const op = request.nextUrl.searchParams.get('op') ?? '';
  const ops: Record<string, () => number> = { inc: () => 1, dec: () => -1 };
  // ok: vygl.typescript.nextjs.route-handler-code-injection
  const result = (ops[op] ?? (() => 0))();
  return NextResponse.json({ result });
}

// Mitigated: the request value is only evaluated after it has been checked
// against an explicit server-side allowlist of permitted expressions.
const ALLOWED_EXPRS = ['1 + 1', '2 * 2'];

export async function PATCH(request: NextRequest) {
  const expr = request.nextUrl.searchParams.get('expr') ?? '';
  if (ALLOWED_EXPRS.includes(expr)) {
    // ok: vygl.typescript.nextjs.route-handler-code-injection
    const result = eval(expr);
    return NextResponse.json({ result });
  }
  return NextResponse.json({ error: 'expression not allowed' }, { status: 400 });
}

export async function DELETE(request: NextRequest) {
  const body = await request.json();
  if (!ALLOWED_EXPRS.includes(body.code)) {
    return NextResponse.json({ error: 'expression not allowed' }, { status: 400 });
  }
  // ok: vygl.typescript.nextjs.route-handler-code-injection
  const fn = new Function('ctx', body.code);
  return NextResponse.json({ out: fn({}) });
}
