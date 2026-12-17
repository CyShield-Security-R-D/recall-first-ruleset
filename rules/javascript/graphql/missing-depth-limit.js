const { ApolloServer } = require("@apollo/server");
const depthLimit = require("graphql-depth-limit");
const { createComplexityLimitRule } = require("graphql-validation-complexity");
const typeDefs = require("./schema");
const resolvers = require("./resolvers");

// ruleid: vygl.javascript.graphql.missing-depth-limit
const server = new ApolloServer({
  typeDefs,
  resolvers,
});

// ok: vygl.javascript.graphql.missing-depth-limit
const guarded = new ApolloServer({
  typeDefs,
  resolvers,
  validationRules: [depthLimit(7), createComplexityLimitRule(1000)],
});

// ok: vygl.javascript.graphql.missing-depth-limit
const plugged = new ApolloServer({
  typeDefs,
  resolvers,
  plugins: [require("./depth-plugin")],
});

module.exports = { server, guarded, plugged };
