const { ApolloServer } = require("@apollo/server");
const typeDefs = require("./schema");
const resolvers = require("./resolvers");

// ruleid: vygl.javascript.graphql.introspection-enabled
const server = new ApolloServer({
  typeDefs,
  resolvers,
  introspection: true,
});

// ok: vygl.javascript.graphql.introspection-enabled
const safeServer = new ApolloServer({
  typeDefs,
  resolvers,
  introspection: false,
});

// ok: vygl.javascript.graphql.introspection-enabled
const noConfig = new ApolloServer({
  typeDefs,
  resolvers,
});

module.exports = { server, safeServer, noConfig };
