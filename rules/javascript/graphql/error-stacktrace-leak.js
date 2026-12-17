const { ApolloServer } = require("@apollo/server");
const typeDefs = require("./schema");
const resolvers = require("./resolvers");

// ruleid: vygl.javascript.graphql.error-stacktrace-leak
const server = new ApolloServer({
  typeDefs,
  resolvers,
  includeStacktraceInErrorResponses: true,
});

// ruleid: vygl.javascript.graphql.error-stacktrace-leak
const legacy = new ApolloServer({
  typeDefs,
  resolvers,
  debug: true,
});

// ok: vygl.javascript.graphql.error-stacktrace-leak
const safe = new ApolloServer({
  typeDefs,
  resolvers,
  includeStacktraceInErrorResponses: false,
});

module.exports = { server, legacy, safe };
