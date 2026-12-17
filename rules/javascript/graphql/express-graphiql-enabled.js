const express = require("express");
const { graphqlHTTP } = require("express-graphql");
const schema = require("./schema");

const app = express();

app.use(
  "/graphql",
  // ruleid: vygl.javascript.graphql.express-graphiql-enabled
  graphqlHTTP({
    schema,
    graphiql: true,
  })
);

app.use(
  "/graphql-safe",
  // ok: vygl.javascript.graphql.express-graphiql-enabled
  graphqlHTTP({
    schema,
    graphiql: process.env.NODE_ENV !== "production",
  })
);

module.exports = app;
