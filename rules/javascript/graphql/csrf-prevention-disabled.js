const { ApolloServer } = require("@apollo/server");
const typeDefs = require("./schema");
const resolvers = require("./resolvers");

// ruleid: vygl.javascript.graphql.csrf-prevention-disabled
const server = new ApolloServer({
  typeDefs,
  resolvers,
  csrfPrevention: false,
});

// ok: vygl.javascript.graphql.csrf-prevention-disabled
const safe = new ApolloServer({
  typeDefs,
  resolvers,
  csrfPrevention: true,
});

// ok: vygl.javascript.graphql.csrf-prevention-disabled
const defaulted = new ApolloServer({
  typeDefs,
  resolvers,
});

module.exports = { server, safe, defaulted };
