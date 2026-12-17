declare const repo: any;

export function bad1(req: any) {
  // ruleid: vygl.typescript.typeorm.find-user-controlled-where
  return repo.find({ where: req.body });
}

export function bad2(req: any) {
  // ruleid: vygl.typescript.typeorm.find-user-controlled-where
  return repo.findOne({ where: req.query });
}

export function bad3(req: any) {
  const filter = req.body.filter;
  // ruleid: vygl.typescript.typeorm.find-user-controlled-where
  return repo.findBy(filter);
}

export function bad4(req: any) {
  // ruleid: vygl.typescript.typeorm.find-user-controlled-where
  return repo.find({ order: req.query.order });
}

export function ok1(id: number) {
  // ok: vygl.typescript.typeorm.find-user-controlled-where
  return repo.findOne({ where: { id } });
}

export function ok2(req: any) {
  const id = Number(req.params.id);
  // ok: vygl.typescript.typeorm.find-user-controlled-where
  return repo.findOneBy({ id });
}

// Regression: `where` built from a plain function parameter (not an HTTP
// request). Mirrors strapi admin user.ts `findOne({ where: { email } })`
// where `email` is a `string` argument. Must NOT fire.
export function ok3(email: string) {
  // ok: vygl.typescript.typeorm.find-user-controlled-where
  return repo.findOne({ where: { email } });
}

// Regression: `strapi.db.query(...)` is an ORM helper, not `req.query`.
// The `.query('admin::user')` method call must not be treated as a source.
export function ok4(registrationToken: string) {
  const db: any = (globalThis as any).strapi.db;
  // ok: vygl.typescript.typeorm.find-user-controlled-where
  return db.query('admin::user').findOne({ where: { registrationToken } });
}

declare const plans: { id: string }[];

export function arrayLookup(req: any) {
  // Array.prototype.find with a predicate closing over request data is not a repository query.
  // ok: vygl.typescript.typeorm.find-user-controlled-where
  return plans.find((plan) => plan.id === req.body.planId);
}
