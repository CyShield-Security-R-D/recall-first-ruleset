// --- review pass 2: a Fastify plugin module never imports fastify; the inline route
// registration is the framework evidence, also when the handler says (req, res) ---
module.exports = async function reviewPlugin(instance, opts) {
  instance.get('/review-plugin', async (req, res) => {
    // ruleid: vygl.javascript.fastify.sql-string-injection
    return instance.pg.query('SELECT * FROM t WHERE a = ' + req.query.a);
  });
};

// --- precision audit (framework gate) ---
// This block sits BEFORE the framework is required: CommonJS code that does not
// use fastify. The old gate alternative `require ...` matched any CommonJS file.
const gateProbeDep = require("lodash");
const gateProbe = (request, out) => {
  // ok: vygl.javascript.fastify.sql-string-injection
  gateProbeDep.raw("SELECT * FROM t WHERE c = " + request.query.c);
};
// --- end precision audit (framework gate) ---

const fastify = require("fastify")();

fastify.get("/users", async (req, reply) => {
  const name = req.query.name;
  // ruleid: vygl.javascript.fastify.sql-string-injection
  const rows = await fastify.pg.query("SELECT * FROM users WHERE name = '" + name + "'");
  return rows;
});

fastify.get("/user/:id", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sql-string-injection
  const rows = await fastify.pg.query(`SELECT * FROM users WHERE id = ${req.params.id}`);
  return rows;
});

fastify.post("/search", async (req, reply) => {
  const term = req.body.term;
  // ruleid: vygl.javascript.fastify.sql-string-injection
  return db.execute("SELECT * FROM posts WHERE title LIKE '%" + term + "%'");
});

fastify.get("/header", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sql-string-injection
  return db.run("SELECT * FROM t WHERE h = '" + req.headers["x-tenant"] + "'");
});

fastify.get("/cookie", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sql-string-injection
  return db.all(`SELECT * FROM s WHERE sid = '${req.cookies.sid}'`);
});

fastify.get("/sqlite/:id", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sql-string-injection
  return sqlite.prepare("SELECT * FROM users WHERE id = " + req.params.id).get();
});

fastify.get("/raw", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sql-string-injection
  return knex.raw("SELECT * FROM t WHERE c = " + req.query.c);
});

fastify.get("/whereRaw", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sql-string-injection
  return knex("t").whereRaw("name = '" + req.query.name + "'");
});

fastify.get("/orderByRaw", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sql-string-injection
  return knex("t").orderByRaw(req.query.sort);
});

fastify.get("/joinRaw", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sql-string-injection
  return knex("t").joinRaw("JOIN " + req.query.tbl + " ON 1=1");
});

fastify.get("/prisma-unsafe", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sql-string-injection
  return prisma.$queryRawUnsafe("SELECT * FROM t WHERE c = " + req.query.c);
});

fastify.get("/prisma-exec", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sql-string-injection
  return prisma.$executeRawUnsafe("DELETE FROM t WHERE id = " + req.params.id);
});

fastify.get("/mssql", async (req, reply) => {
  const request = pool.request();
  // ruleid: vygl.javascript.fastify.sql-string-injection
  return request.query("SELECT * FROM t WHERE id = " + req.params.id);
});

fastify.get("/oracle-many", async (req, reply) => {
  const conn = await oracledb.getConnection();
  // ruleid: vygl.javascript.fastify.sql-string-injection
  return conn.executeMany("INSERT INTO t VALUES (" + req.body.v + ")", []);
});

fastify.get("/each", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sql-string-injection
  return sqlite.each("SELECT * FROM t WHERE c = " + req.query.c, () => {});
});

fastify.get("/safe/:id", async (req, reply) => {
  // ok: vygl.javascript.fastify.sql-string-injection
  const rows = await fastify.pg.query("SELECT * FROM users WHERE id = $1", [req.params.id]);
  return rows;
});

fastify.get("/safe-static", async (req, reply) => {
  // ok: vygl.javascript.fastify.sql-string-injection
  return fastify.pg.query("SELECT count(*) FROM users");
});

fastify.get("/safe-num/:id", async (req, reply) => {
  // ok: vygl.javascript.fastify.sql-string-injection
  return fastify.pg.query("SELECT * FROM users WHERE id = " + Number(req.params.id));
});

fastify.get("/safe-int", async (req, reply) => {
  // ok: vygl.javascript.fastify.sql-string-injection
  return fastify.pg.query("SELECT * FROM users WHERE id = " + parseInt(req.query.id, 10));
});

// Not a Fastify request object, and outside any handler: must NOT be flagged.
const cfg = loadConfig();
// ok: vygl.javascript.fastify.sql-string-injection
db.query("SELECT * FROM t WHERE id = " + cfg.body.id);

module.exports = fastify;

// --- precision audit ---
// A two-parameter callback is not a Fastify handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.fastify.sql-string-injection
    db.query("SELECT * FROM notes WHERE text = '" + comment.body + "'");
    return index;
  });
}

// --- review pass 3: shorthand route declaration, fastify.get(path, { schema, handler }),
// is an inline registration whatever the handler parameters are called ---
fastify.post("/review-shorthand", {
  schema: {},
  handler: async (q, r) => {
    // ruleid: vygl.javascript.fastify.sql-string-injection
    return fastify.pg.query('SELECT * FROM t WHERE a = ' + q.query.a);
  },
});

// the same key on an object that is not a route declaration is not a handler
const reviewQueueWorker = {
  handler: async (job, done) => {
    // ok: vygl.javascript.fastify.sql-string-injection
    return fastify.pg.query('SELECT * FROM t WHERE a = ' + job.query.a);
  },
};

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.fastify.sql-string-injection
  const rows = await fastify.pg.query("SELECT * FROM users WHERE name = '" + payload.name + "'");
  return rows;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.fastify.sql-string-injection
  const rows = await fastify.pg.query("SELECT * FROM users WHERE name = '" + payload.name + "'");
  return rows;
});
