// Semantic tests for vygl.typescript.nextjs.route-handler-ssrf (spec revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
import { NextRequest, NextResponse } from "next/server";

const ALLOWED = new Set(["news.example.org"]);

export async function GET(request: NextRequest) {
  const target = request.nextUrl.searchParams.get("url");
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  const r = await fetch(target!);
  return NextResponse.json({ status: r.status });
}

export async function POST(request: Request) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf
  const r = await fetch(`https://${body.host}/api/notify`, { method: "POST" });
  return NextResponse.json({ status: r.status });
}

export async function PUT(request: Request) {
  const raw = new URL(request.url).searchParams.get("u") ?? "";
  if (!ALLOWED.has(new URL(raw).hostname)) {
    return new NextResponse(null, { status: 400 });
  }
  // ok: vygl.typescript.nextjs.route-handler-ssrf
  const r = await fetch(raw, { redirect: "manual" });
  return NextResponse.json({ status: r.status });
}

export async function PATCH(request: NextRequest) {
  const raw = request.nextUrl.searchParams.get("u") ?? "";
  const host = new URL(raw).hostname;
  if (![...ALLOWED].includes(host)) return new NextResponse(null, { status: 400 });
  // todook: vygl.typescript.nextjs.route-handler-ssrf
  return NextResponse.json({ status: (await fetch(raw, { redirect: "manual" })).status });
}

export async function DELETE() {
  // ok: vygl.typescript.nextjs.route-handler-ssrf
  return NextResponse.json({ status: (await fetch("https://api.example.org/health")).status });
}
