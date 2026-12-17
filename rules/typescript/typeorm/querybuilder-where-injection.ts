declare const repo: any;

export function bad1(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").where("u.name = '" + req.body.name + "'").getMany();
}

export function bad2(req: any, res: any) {
  const role = req.query.role;
  // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").andWhere(`u.role = '${role}'`).getMany();
}

export function bad3(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").orWhere("u.email = " + req.params.email).getMany();
}

export function bad4(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").having(`COUNT(*) > ${req.query.n}`).getMany();
}

export function ok1(name: string) {
  // ok: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").where("u.name = :name", { name }).getMany();
}

export function ok2(req: any, res: any) {
  // ok: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").andWhere("u.role = :role", { role: req.body.role }).getMany();
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.query.role` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").where(`u.role = '${cfg.query.role}'`).getMany();
}
