const jwt = require('koa-jwt');
const jsonwebtoken = require('jsonwebtoken');

// ruleid: vygl.javascript.koa.jwt-verification-disabled
app.use(jwt({ secret: 'shh', passthrough: true }));

function readClaims(token) {
  // ruleid: vygl.javascript.koa.jwt-verification-disabled
  return jsonwebtoken.decode(token);
}

function verify(token) {
  // ok: vygl.javascript.koa.jwt-verification-disabled
  return jsonwebtoken.verify(token, key, { algorithms: ['RS256'] });
}
