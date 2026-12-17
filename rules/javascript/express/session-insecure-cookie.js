const express = require("express");
const session = require("express-session");
const app = express();

app.use(
  // ruleid: vygl.javascript.express.session-insecure-cookie
  session({ secret: "s3cret", cookie: { secure: false, httpOnly: true } })
);

app.use(
  // ruleid: vygl.javascript.express.session-insecure-cookie
  session({ secret: "s3cret", cookie: { httpOnly: false } })
);

app.use(
  // ok: vygl.javascript.express.session-insecure-cookie
  session({ secret: "s3cret", cookie: { secure: true, httpOnly: true, sameSite: "strict" } })
);
