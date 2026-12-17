const express = require('express');
const expressJwt = require('express-jwt');
const { expressjwt } = require('express-jwt');
const denylist = require('./token-denylist');

const gateway = express();
const signingKey = process.env.GATEWAY_JWT_KEY;

// ruleid: vygl.javascript.express.jwt-missing-revocation-check
gateway.use('/orders', expressJwt({ secret: signingKey, algorithms: ['HS256'] }));

// ruleid: vygl.javascript.express.jwt-missing-revocation-check
const requireToken = expressjwt({
  algorithms: ['RS256'],
  secret: loadPublicKey(),
  audience: 'gateway',
});
gateway.use('/invoices', requireToken);

// ruleid: vygl.javascript.express.jwt-missing-revocation-check
gateway.use('/legacy', expressJwt.expressjwt({ secret: signingKey, algorithms: ['HS256'] }));

// ok: vygl.javascript.express.jwt-missing-revocation-check
gateway.use('/payments', expressJwt({ secret: signingKey, algorithms: ['HS256'], isRevoked: denylist.check }));

// ok: vygl.javascript.express.jwt-missing-revocation-check
const requireLiveToken = expressjwt({
  secret: loadPublicKey(),
  algorithms: ['RS256'],
  isRevoked: denylist.lookupByJti,
});
gateway.use('/admin', requireLiveToken);

// ok: vygl.javascript.express.jwt-missing-revocation-check
const cookieOptions = buildCookieOptions({ secret: signingKey, httpOnly: true });
