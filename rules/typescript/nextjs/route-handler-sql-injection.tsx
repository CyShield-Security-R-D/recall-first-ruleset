import { NextRequest, NextResponse } from 'next/server';
import { pool, client } from '@/lib/db';
import { prisma } from '@/lib/prisma';
import knex from 'knex';
import { Sequelize } from 'sequelize';

declare const db: any;
declare const knexDb: any;
declare const sequelize: any;
declare const mssqlRequest: any;

// ---- pg / generic pool ----

export async function GET(request: NextRequest) {
  const id = request.nextUrl.searchParams.get('id');
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  const rows = await pool.query(`SELECT * FROM users WHERE id = ${id}`);
  return NextResponse.json(rows);
}

export async function legacyHandler(req: any, res: any) {
  const name = req.query.name;
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
  res.json(rows);
}

// ---- Prisma ----

export async function POST(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  const rows = await prisma.$queryRawUnsafe(`SELECT * FROM t WHERE name = '${body.name}'`);
  return NextResponse.json(rows);
}

export async function DELETE(request: NextRequest) {
  const id = request.nextUrl.searchParams.get('id');
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  await prisma.$executeRawUnsafe("DELETE FROM items WHERE id = " + id);
  return NextResponse.json({ ok: true });
}

// ---- Knex ----

export async function getByFilter(request: NextRequest) {
  const col = request.nextUrl.searchParams.get('sortBy');
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  return knexDb('users').orderByRaw(col);
}

export async function getWithWhere(request: NextRequest) {
  const filter = request.nextUrl.searchParams.get('filter');
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  return knexDb('users').whereRaw(filter);
}

// ---- Sequelize ----

export async function getSequelize(req: any, res: any) {
  const id = req.query.id;
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  return sequelize.query(`SELECT * FROM users WHERE id = ${id}`);
}

export async function getSeqLiteral(req: any, res: any) {
  const col = req.query.orderBy;
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  return db.findAll({ order: Sequelize.literal(col) });
}

// ---- mssql ----

export async function getMssql(req: any, res: any) {
  const name = req.body.name;
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  return mssqlRequest.batch("SELECT * FROM users WHERE name = '" + name + "'");
}

// ---- Safe variants ----

export async function safeGet(request: NextRequest) {
  const id = request.nextUrl.searchParams.get('id');
  // ok: vygl.typescript.nextjs.route-handler-sql-injection
  const rows = await pool.query('SELECT * FROM users WHERE id = $1', [id]);
  return NextResponse.json(rows);
}

export async function safeKnex(request: NextRequest) {
  const id = request.nextUrl.searchParams.get('id');
  // ok: vygl.typescript.nextjs.route-handler-sql-injection
  return knexDb('users').where('id', id);
}
