declare const repo: any;

export function bad1(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").orderBy(req.query.sort).getMany();
}

export function bad2(req: any, res: any) {
  const col = req.body.column;
  // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").orderBy(`u.${col}`, "ASC").getMany();
}

export function bad3(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").addGroupBy(req.params.g).getMany();
}

export function bad4(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").addSelect(req.query.field).getMany();
}

export function ok1() {
  // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").orderBy("u.createdAt", "DESC").getMany();
}

export function ok2(req: any, res: any) {
  const dir = req.query.dir === "asc" ? "ASC" : "DESC";
  // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").orderBy("u.name", dir).getMany();
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.query.sort` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").orderBy(cfg.query.sort).getMany();
}

// Numeric coercion sanitizer: Number() output cannot carry SQL identifiers.
export function okNumericPage(req: any, res: any) {
  const page = Number(req.query.page);
  // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").addSelect(`u.col_${page}`).getMany();
}
