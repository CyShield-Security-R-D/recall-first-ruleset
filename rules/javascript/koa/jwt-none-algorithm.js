const jwt = require('koa-jwt');
const jsonwebtoken = require('jsonwebtoken');

// ruleid: vygl.javascript.koa.jwt-none-algorithm
app.use(jwt({ secret: 'shh', algorithms: ['HS256', 'none'] }));

function check(token) {
  // ruleid: vygl.javascript.koa.jwt-none-algorithm
  return jsonwebtoken.verify(token, key, { algorithms: ['none'] });
}

// ok: vygl.javascript.koa.jwt-none-algorithm
app.use(jwt({ secret: 'shh', algorithms: ['HS256'] }));
