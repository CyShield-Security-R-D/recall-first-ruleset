import { Raw } from "typeorm";

declare const repo: any;

export function bad1(req: any) {
  const v = req.query.v;
  // ruleid: vygl.typescript.typeorm.raw-find-operator-injection
  return repo.find({ where: { age: Raw((alias) => `${alias} > ${v}`) } });
}

export function bad2(req: any) {
  // ruleid: vygl.typescript.typeorm.raw-find-operator-injection
  return repo.find({ where: { name: Raw((alias) => alias + " = '" + req.body.name + "'") } });
}

export function ok1(date: string) {
  // ok: vygl.typescript.typeorm.raw-find-operator-injection
  return repo.find({ where: { d: Raw((alias) => `${alias} > :date`, { date }) } });
}

export function ok2(date: string) {
  // ok: vygl.typescript.typeorm.raw-find-operator-injection
  return repo.find({ where: { d: Raw((alias) => `${alias} > :date`, { date }) } });
}
