import { PrismaClient } from '@prisma/client';
import { NextRequest, NextResponse } from 'next/server';

const prisma = new PrismaClient();

export async function GET(req: NextRequest) {
  const q = req.nextUrl.searchParams.get('q');
  // ruleid: vygl.typescript.prisma.raw-unsafe-nextjs-source
  const rows = await prisma.$queryRawUnsafe(`SELECT * FROM docs WHERE body LIKE '%${q}%'`);
  return NextResponse.json(rows);
}

export default async function Page(props: { searchParams: { slug: string } }) {
  const slug = props.searchParams.slug;
  // ruleid: vygl.typescript.prisma.raw-unsafe-nextjs-source
  const rows = await prisma.$queryRawUnsafe('SELECT * FROM docs WHERE slug = ' + slug);
  return rows;
}

export async function POST(req: NextRequest) {
  const id = Number(req.nextUrl.searchParams.get('id'));
  // ok: vygl.typescript.prisma.raw-unsafe-nextjs-source
  const rows = await prisma.$queryRawUnsafe('SELECT * FROM docs WHERE id = $1', id);
  return NextResponse.json(rows);
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const widget: any;

// `searchParams`-shaped member on a non-URL, non-props object outside a page
// component: the old unanchored rule treated this as Next.js request taint.
export async function okNotNextInput() {
  const q = widget.searchParams.get('q');
  // ok: vygl.typescript.prisma.raw-unsafe-nextjs-source
  return prisma.$queryRawUnsafe(`SELECT * FROM docs WHERE body LIKE '%${q}%'`);
}
