// Repair example for vygl.typescript.pg.query-injection -- REPAIRED version.
// sql-injection#bind-parameters: constant SQL text, value passed as $1.
export interface Queryable {
  query(text: string, values?: unknown[]): Promise<{ rows: any[] }>;
}

export function makeHandlers(pool: Queryable) {
  return {
    findUser: async (req: any, res: any) => {
      const r = await pool.query("SELECT id, name, role FROM users WHERE name = $1", [String(req.query.name ?? "")]);
      res.json(r.rows);
    },
  };
}
