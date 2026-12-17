// Repair example for vygl.typescript.pg.query-injection -- VULNERABLE version.
// A user lookup built by string concatenation on a node-postgres style pool.
export interface Queryable {
  query(text: string, values?: unknown[]): Promise<{ rows: any[] }>;
}

export function makeHandlers(pool: Queryable) {
  return {
    findUser: async (req: any, res: any) => {
      const r = await pool.query("SELECT id, name, role FROM users WHERE name = '" + req.query.name + "'");
      res.json(r.rows);
    },
  };
}
